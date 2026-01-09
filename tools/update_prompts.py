"""
Python reimplementation of tools/updatePrompts.js with a read-only workflow.

Key behavior:
- Reads a prompts JSON file (same shape used by the original JS script).
- Reconstructs prompt markdown with metadata comments.
- Counts tokens using tiktoken (fallback heuristic if missing).
- Generates best-effort prompt permutations with default variable values.
- Writes everything to a separate output directory so original files remain untouched.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import textwrap
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

try:
    import tiktoken
except ImportError:  # pragma: no cover - fallback path
    tiktoken = None


ROOT_DIR = Path(__file__).resolve().parent.parent
SYSTEM_PROMPTS_DIR = ROOT_DIR / "system-prompts"
DEFAULT_OUTPUT_ROOT = ROOT_DIR / "python-output"


# ---- Utilities -----------------------------------------------------------------


def name_to_filename(name: str) -> str:
    """Mirror JS nameToFilename logic."""
    prefix = ""
    name_part = name

    if name.startswith("Agent Prompt: "):
        prefix = "agent-prompt-"
        name_part = name[len("Agent Prompt: ") :]
    elif name.startswith("System Prompt: "):
        prefix = "system-prompt-"
        name_part = name[len("System Prompt: ") :]
    elif name.startswith("System Reminder: "):
        prefix = "system-reminder-"
        name_part = name[len("System Reminder: ") :]
    elif name.startswith("Tool Description: "):
        prefix = "tool-description-"
        name_part = name[len("Tool Description: ") :]
    elif name.startswith("Data: "):
        prefix = "data-"
        name_part = name[len("Data: ") :]

    filename = (
        name_part.lower()
        .replace("\n", " ")
        .replace("\t", " ")
        .strip()
    )
    filename = "-".join(filename.split())
    cleaned = []
    for ch in filename:
        if ch.isalnum() or ch in "_-":
            cleaned.append(ch)
        else:
            cleaned.append("-")
    filename = "".join(cleaned)
    while "--" in filename:
        filename = filename.replace("--", "-")
    filename = filename.strip("-")
    return f"{prefix}{filename}.md"


def reconstruct_prompt(prompt: Mapping) -> str:
    pieces: List[str] = prompt.get("pieces", []) or []
    identifiers: List = prompt.get("identifiers", []) or []
    identifier_map: Dict[str, str] = prompt.get("identifierMap", {}) or {}

    if not pieces:
        return ""
    if len(pieces) == 1:
        return pieces[0]

    result = []
    identifier_index = 0
    for idx, piece in enumerate(pieces):
        result.append(piece)
        if idx < len(pieces) - 1 and identifier_index < len(identifiers):
            identifier_id = str(identifiers[identifier_index])
            var_name = identifier_map.get(identifier_id, "")
            result.append(var_name)
            identifier_index += 1
    return "".join(result)


def create_markdown_content(prompt: Mapping, reconstructed_content: str) -> str:
    description = prompt.get("description", "") or ""
    version = prompt.get("version", "")
    identifier_map: Dict[str, str] = prompt.get("identifierMap", {}) or {}
    variables = list(identifier_map.values())

    lines = ["<!--"]
    lines.append(f"name: '{prompt.get('name', 'Unknown')}'")
    if "\n" in description:
        formatted_desc = ">\n  " + description.replace("\n", "\n  ")
        lines.append(f"description: {formatted_desc}")
    else:
        lines.append(f"description: {description}")
    lines.append(f"ccVersion: {version}")
    if variables:
        lines.append("variables:")
        for var_name in variables:
            lines.append(f"  - {var_name}")
    lines.append("-->")
    lines.append(reconstructed_content.rstrip("\n"))
    content = "\n".join(lines)
    if not content.endswith("\n"):
        content += "\n"
    return content


# ---- Token counting ------------------------------------------------------------


def _get_encoder(encoding_name: str):
    if tiktoken:
        try:
            return tiktoken.get_encoding(encoding_name)
        except Exception:
            pass
    return None


def count_tokens(text: str, encoder) -> int:
    if encoder:
        try:
            return len(encoder.encode(text))
        except Exception:
            pass
    # Fallback heuristic: ~4 chars per token
    return math.ceil(len(text) / 4) if text else 0


# ---- Categorization / README-style summaries ----------------------------------


def categorize_prompt(name: str) -> Tuple[str, Optional[str]]:
    if name.startswith("Agent Prompt: "):
        name_part = name[len("Agent Prompt: ") :]
        if any(name_part.startswith(sub) for sub in ("Explore", "Plan mode (enhanced)", "Task tool")):
            return "Agent Prompts", "Sub-agents"
        if any(sub in name_part for sub in ("Agent creation architect", "CLAUDE.md creation", "Status line setup")):
            return "Agent Prompts", "Creation Assistants"
        if name_part.startswith("/") or "slash command" in name_part:
            return "Agent Prompts", "Slash commands"
        return "Agent Prompts", "Utilities"
    if name.startswith("System Prompt: "):
        return "System Prompt", None
    if name.startswith("System Reminder: "):
        return "System Reminders", None
    if name.startswith("Tool Description: "):
        if "(" in name and ")" in name:
            return "Builtin Tool Descriptions", "Additional notes for some Tool Descriptions"
        return "Builtin Tool Descriptions", None
    if name.startswith("Data: "):
        return "Data", None
    return "Other", None


def create_readme_entry(prompt: Mapping, filename: str, tokens: int) -> str:
    prompt_name = prompt.get("name", filename)
    token_str = f"({tokens} tks)"
    description = (prompt.get("description") or "").replace("\n", " ").strip()
    return f"- [{prompt_name}](./system-prompts/{filename}) {token_str} - {description}."


# ---- Permutation helpers ------------------------------------------------------


DEFAULT_VAR_VALUES: Dict[str, List[str]] = {
    # High-signal prompt variables seen in system prompts
    "OUTPUT_STYLE_CONFIG": [
        "Use concise CLI-friendly markdown. No emojis unless requested.",
        "Keep explanations short; prefer bullets.",
    ],
    "SECURITY_POLICY": [
        "Follow least privilege; never exfiltrate secrets; avoid arbitrary URLs.",
        "Decline unsafe actions; sanitize inputs; no credential exposure.",
    ],
    "TASK_TOOL_NAME": ["task", "bash-task"],
    "CLAUDE_CODE_GUIDE_SUBAGENT_TYPE": ["guide", "mentor"],
    "BASH_TOOL_NAME": ["bash", "shell"],
    "AVAILABLE_TOOLS_SET": ["bash,read,edit,write", "bash,read-only"],
    "TODO_TOOL_OBJECT": ["todo", "taskList"],
    "ASKUSERQUESTION_TOOL_NAME": ["askUser", "ask-user"],
    "AGENT_TOOL_USAGE_NOTES": [
        "Use tools sparingly; narrate intent before long actions.",
        "Prefer read-only inspection before edits.",
    ],
    "WEBFETCH_TOOL_NAME": ["webFetch", "httpFetch"],
    "READ_TOOL_NAME": ["readFile", "read"],
    "EDIT_TOOL_NAME": ["editFile", "edit"],
    "WRITE_TOOL_NAME": ["writeFile", "write"],
    "EXPLORE_AGENT": ["explore", "scout"],
    "GLOB_TOOL_NAME": ["glob", "ls-glob"],
    "GREP_TOOL_NAME": ["rg", "ripgrep"],
    "ALLOWED_TOOLS_STRING_BUILDER": ["bash,read,edit,write", "bash,read"],
    "ALLOWED_TOOL_PREFIXES": ["bash,read,edit,write", "bash,read"],
    # Common generics
    "PROJECT_NAME": ["Atlas", "Nova"],
    "USER_ROLE": ["Senior engineer", "Data scientist"],
    "LANGUAGE": ["Python", "TypeScript"],
    "FRAMEWORK": ["FastAPI", "Next.js"],
}


def default_values_for(var_name: str) -> List[str]:
    if var_name in DEFAULT_VAR_VALUES:
        return DEFAULT_VAR_VALUES[var_name]
    lowered = var_name.lower()
    if "tool" in lowered:
        return [f"{lowered}-tool", f"{lowered}-helper"]
    if any(term in lowered for term in ("policy", "notes", "guide")):
        return ["Use best practices and avoid risky actions.", "Document reasoning briefly."]
    if any(term in lowered for term in ("name", "title")):
        return [f"{var_name.lower()}-example", "sample-name"]
    return [f"{var_name.lower()}-value"]


def render_with_values(template: str, values: Mapping[str, str]) -> str:
    """Lightweight substitution: replaces ${VAR} tokens; leaves complex JS expressions intact."""
    rendered = template
    for key, value in values.items():
        rendered = rendered.replace(f"${{{key}}}", value)
    return rendered


@dataclass
class PermutationResult:
    scenario_index: int
    values: Dict[str, str]
    rendered: str
    tokens: int
    filename: str


def generate_permutations(
    prompt: Mapping,
    reconstructed: str,
    encoder,
    max_permutations: int = 12,
) -> List[PermutationResult]:
    identifier_map: Dict[str, str] = prompt.get("identifierMap", {}) or {}
    variables = list(identifier_map.values())
    if not variables:
        return []

    value_lists: List[List[str]] = [default_values_for(v) for v in variables]
    total = math.prod(len(v) for v in value_lists) if value_lists else 0
    product_iter = itertools.islice(itertools.product(*value_lists), max_permutations)

    results: List[PermutationResult] = []
    for idx, combo in enumerate(product_iter, start=1):
        values = dict(zip(variables, combo))
        rendered = render_with_values(reconstructed, values)
        tokens = count_tokens(rendered, encoder)
        filename = f"{name_to_filename(prompt.get('name', 'prompt')).replace('.md','')}--scenario-{idx:02d}.md"
        results.append(
            PermutationResult(
                scenario_index=idx,
                values=values,
                rendered=rendered,
                tokens=tokens,
                filename=filename,
            )
        )

    if total > max_permutations:
        note = textwrap.dedent(
            f"""\
            [info] permutations capped at {max_permutations} of {total} combinations for prompt '{prompt.get('name', '')}'.
            """
        ).strip()
        print(note)
    return results


# ---- Core workflow ------------------------------------------------------------


@dataclass
class PromptOutput:
    prompt: Mapping
    filename: str
    reconstructed: str
    tokens: int
    permutations: List[PermutationResult]


def load_prompts_json(path: Path) -> Mapping:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def write_prompt_outputs(
    outputs_dir: Path,
    prompt_outputs: Sequence[PromptOutput],
) -> None:
    system_dir = outputs_dir / "system-prompts"
    perms_dir = outputs_dir / "permutations"
    system_dir.mkdir(parents=True, exist_ok=True)
    perms_dir.mkdir(parents=True, exist_ok=True)

    for po in prompt_outputs:
        md_path = system_dir / po.filename
        md_path.write_text(
            create_markdown_content(po.prompt, po.reconstructed),
            encoding="utf-8",
        )
        for perm in po.permutations:
            perm_path = perms_dir / perm.filename
            header = [
                "<!--",
                "scenario values:",
                *[f"{k}: {v}" for k, v in perm.values.items()],
                "-->",
                perm.rendered.rstrip("\n"),
            ]
            content = "\n".join(header)
            if not content.endswith("\n"):
                content += "\n"
            perm_path.write_text(content, encoding="utf-8")


def write_summary(outputs_dir: Path, prompt_outputs: Sequence[PromptOutput], version: str) -> None:
    readme_path = outputs_dir / "README.generated.md"
    lines = [
        f"# Generated prompts for v{version}",
        "",
        "This directory was produced by `tools/update_prompts.py` without modifying original files.",
        "",
        "| Prompt | File | Tokens | Permutations |",
        "| --- | --- | --- | --- |",
    ]
    for po in prompt_outputs:
        link = f"./system-prompts/{po.filename}"
        lines.append(f"| {po.prompt.get('name','')} | {link} | {po.tokens} | {len(po.permutations)} |")
    lines.append("")
    lines.append("## Notes")
    lines.append("- Token counts use `tiktoken` (o200k_base) or a fallback heuristic if the package is missing.")
    lines.append("- Permutations replace plain `${VAR}` placeholders with default example values; complex JS expressions are left intact.")
    lines.append("- Outputs live under this directory only; original prompt files are unchanged.")
    readme_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    summary_json = {
        "version": version,
        "prompt_count": len(prompt_outputs),
        "prompts": [
            {
                "name": po.prompt.get("name"),
                "filename": po.filename,
                "tokens": po.tokens,
                "permutations": [
                    {
                        "filename": perm.filename,
                        "values": perm.values,
                        "tokens": perm.tokens,
                    }
                    for perm in po.permutations
                ],
            }
            for po in prompt_outputs
        ],
    }
    (outputs_dir / "summary.json").write_text(
        json.dumps(summary_json, indent=2),
        encoding="utf-8",
    )


# ---- CLI ----------------------------------------------------------------------


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Python port of updatePrompts.js (safe, read-only outputs).",
    )
    parser.add_argument(
        "json_path",
        type=Path,
        help="Path to prompts JSON (e.g., prompts-2.0.44.json)",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Output directory; defaults to python-output/<version> next to this script.",
    )
    parser.add_argument(
        "--encoder",
        default="o200k_base",
        help="tiktoken encoding name; default o200k_base.",
    )
    parser.add_argument(
        "--max-permutations",
        type=int,
        default=12,
        help="Maximum permutations per prompt (caps cartesian explosion).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    data = load_prompts_json(args.json_path)
    prompts = data.get("prompts", []) or []
    version = data.get("version", "unknown")
    encoder = _get_encoder(args.encoder)

    output_dir = args.output_dir or (DEFAULT_OUTPUT_ROOT / version)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    prompt_outputs: List[PromptOutput] = []
    for prompt in prompts:
        name = prompt.get("name", "prompt")
        filename = name_to_filename(name)
        reconstructed = reconstruct_prompt(prompt)
        tokens = count_tokens(reconstructed, encoder)
        perms = generate_permutations(
            prompt=prompt,
            reconstructed=reconstructed,
            encoder=encoder,
            max_permutations=args.max_permutations,
        )
        prompt_outputs.append(
            PromptOutput(
                prompt=prompt,
                filename=filename,
                reconstructed=reconstructed,
                tokens=tokens,
                permutations=perms,
            )
        )

    write_prompt_outputs(output_dir, prompt_outputs)
    write_summary(output_dir, prompt_outputs, version)
    print(f"Wrote {len(prompt_outputs)} prompts to {output_dir}")


if __name__ == "__main__":
    main()
