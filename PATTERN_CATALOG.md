# Prompt Fragmentation Pattern Catalog

## Overview

This document provides practical implementation patterns inspired by the Claude Code system prompt architecture. Each pattern includes code examples showing how to implement modular prompt engineering in your own AI systems.

## Pattern 1: Basic Fragmentation

### Problem
Managing a monolithic 10,000+ token prompt becomes unwieldy as features grow.

### Solution
Break prompts into functional fragments with clear boundaries.

### Implementation

```python
class PromptFragment:
    def __init__(self, name: str, content: str, variables: list = None):
        self.name = name
        self.content = content
        self.variables = variables or []

    def render(self, **kwargs) -> str:
        """Render fragment with variable substitution"""
        result = self.content
        for var_name, var_value in kwargs.items():
            result = result.replace(f"${{{var_name}}}", str(var_value))
        return result

# Fragment Definitions
fragments = {
    "system_role": PromptFragment(
        name="system_role",
        content="You are ${ROLE}, a ${DOMAIN} assistant specializing in ${SPECIALTY}.",
        variables=["ROLE", "DOMAIN", "SPECIALTY"]
    ),

    "capabilities": PromptFragment(
        name="capabilities",
        content="Your capabilities include:\n${CAPABILITY_LIST}",
        variables=["CAPABILITY_LIST"]
    ),

    "guidelines": PromptFragment(
        name="guidelines",
        content="Always follow these guidelines:\n${GUIDELINE_LIST}",
        variables=["GUIDELINE_LIST"]
    )
}

# Assembly Function
def assemble_prompt(fragments_to_include: list, **kwargs) -> str:
    assembled = []
    for fragment_name in fragments_to_include:
        if fragment_name in fragments:
            rendered = fragments[fragment_name].render(**kwargs)
            assembled.append(rendered)
    return "\n\n".join(assembled)

# Usage
base_prompt = assemble_prompt(
    fragments_to_include=["system_role", "capabilities", "guidelines"],
    ROLE="Software Architect",
    DOMAIN="software development",
    SPECIALTY="system design",
    CAPABILITY_LIST="- System architecture\n- Code review\n- Performance optimization",
    GUIDELINE_LIST="- Prioritize simplicity\n- Document decisions\n- Consider trade-offs"
)
```

## Pattern 2: Conditional Assembly

### Problem
Different contexts require different prompt components (e.g., development vs production, expert vs novice).

### Solution
Use conditional logic to assemble context-appropriate prompts.

### Implementation

```python
from enum import Enum
from typing import Dict, List, Callable

class Context(Enum):
    DEVELOPMENT = "development"
    PRODUCTION = "production"
    DEBUG = "debug"
    LEARNING = "learning"

class UserLevel(Enum):
    NOVICE = "novice"
    INTERMEDIATE = "intermediate"
    EXPERT = "expert"

class ConditionalPromptAssembler:
    def __init__(self):
        self.fragments = {}
        self.conditions = []

    def add_fragment(self, name: str, content: str, condition: Callable = None):
        """Add fragment with optional condition"""
        self.fragments[name] = {
            "content": content,
            "condition": condition or (lambda ctx: True)
        }

    def assemble(self, context: Context, user_level: UserLevel, **kwargs) -> str:
        assembled = []
        context_data = {
            "context": context,
            "user_level": user_level,
            **kwargs
        }

        for name, fragment_data in self.fragments.items():
            if fragment_data["condition"](context_data):
                rendered = self._render_fragment(fragment_data["content"], **kwargs)
                assembled.append(rendered)

        return "\n\n".join(assembled)

    def _render_fragment(self, content: str, **kwargs) -> str:
        result = content
        for var_name, var_value in kwargs.items():
            if isinstance(var_value, Enum):
                var_value = var_value.value
            result = result.replace(f"${{{var_name}}}", str(var_value))
        return result

# Define Fragments with Conditions
assembler = ConditionalPromptAssembler()

# Base system role (always included)
assembler.add_fragment(
    "system_role",
    "You are ${ROLE}, a ${DOMAIN} assistant."
)

# Debug-specific guidance
assembler.add_fragment(
    "debug_guidance",
    "Enable detailed logging and step-by-step analysis.",
    condition=lambda ctx: ctx["context"] == Context.DEBUG
)

# Production safety checks
assembler.add_fragment(
    "production_safety",
    "CRITICAL: Always validate inputs and handle errors gracefully.",
    condition=lambda ctx: ctx["context"] == Context.PRODUCTION
)

# User-level explanations
assembler.add_fragment(
    "novice_explanations",
    "Provide detailed explanations with examples for each concept.",
    condition=lambda ctx: ctx["user_level"] == UserLevel.NOVICE
)

assembler.add_fragment(
    "expert_summary",
    "Provide concise summaries and focus on edge cases.",
    condition=lambda ctx: ctx["user_level"] == UserLevel.EXPERT
)

# Usage Examples
dev_prompt = assembler.assemble(
    context=Context.DEVELOPMENT,
    user_level=UserLevel.NOVICE,
    ROLE="Software Engineer",
    DOMAIN="backend systems"
)

prod_prompt = assembler.assemble(
    context=Context.PRODUCTION,
    user_level=UserLevel.EXPERT,
    ROLE="Software Engineer",
    DOMAIN="backend systems"
)
```

## Pattern 3: Tool-Specific Descriptions

### Problem
AI system needs detailed, tool-specific instructions that vary by context.

### Solution
Create modular tool descriptions that can be included/excluded based on available tools.

### Implementation

```python
class ToolRegistry:
    def __init__(self):
        self.tools = {}
        self.descriptions = {}

    def register_tool(self, name: str, description: str, parameters: dict):
        self.tools[name] = {
            "description": description,
            "parameters": parameters
        }

    def add_tool_description(self, tool_name: str, prompt_content: str):
        if tool_name not in self.descriptions:
            self.descriptions[tool_name] = []
        self.descriptions[tool_name].append(prompt_content)

    def generate_tool_section(self, available_tools: List[str]) -> str:
        sections = []
        for tool in available_tools:
            if tool in self.descriptions:
                tool_desc = f"### Tool: {tool}\n"
                tool_desc += f"Description: {self.tools[tool]['description']}\n\n"
                tool_desc += "\n\n".join(self.descriptions[tool])
                sections.append(tool_desc)
        return "\n\n".join(sections)

# Tool-Specific Fragments
registry = ToolRegistry()

# Register tools
registry.register_tool(
    "database_query",
    "Execute SQL queries on connected databases",
    {"query": "string", "parameters": "dict"}
)

registry.register_tool(
    "file_search",
    "Search for files and content",
    {"pattern": "string", "path": "string", "recursive": "boolean"}
)

registry.register_tool(
    "code_execution",
    "Execute code in isolated environment",
    {"language": "string", "code": "string", "timeout": "integer"}
)

# Add tool-specific guidance
registry.add_tool_description(
    "database_query",
    """
    IMPORTANT: Always validate SQL queries before execution.
    - Use parameterized queries to prevent injection
    - Test queries with EXPLAIN first for complex operations
    - Limit result sets with WHERE clauses
    """
)

registry.add_tool_description(
    "code_execution",
    """
    SECURITY NOTES:
    - Never execute code from untrusted sources
    - Always set appropriate timeouts
    - Use sandbox environments for testing
    - Validate inputs before execution
    """
)

# Generate prompt with available tools
def build_system_prompt(available_tools: List[str]) -> str:
    base_prompt = "You are an AI assistant with access to various tools."

    tool_section = registry.generate_tool_section(available_tools)

    if tool_section:
        base_prompt += f"\n\nAvailable Tools:\n\n{tool_section}"

    return base_prompt

# Usage
system_prompt = build_system_prompt(["database_query", "code_execution"])
```

## Pattern 4: Multi-Agent Orchestration

### Problem
System needs to spawn specialized sub-agents with appropriate instructions.

### Solution
Template-based agent prompt generation with shared components.

### Implementation

```python
from dataclasses import dataclass
from typing import Optional

@dataclass
class AgentSpec:
    name: str
    role: str
    capabilities: List[str]
    constraints: List[str]
    shared_context: Optional[dict] = None

class AgentPromptGenerator:
    def __init__(self):
        self.base_templates = {}
        self.shared_components = {}

    def register_template(self, agent_type: str, template: str):
        self.base_templates[agent_type] = template

    def add_shared_component(self, name: str, content: str):
        self.shared_components[name] = content

    def generate_agent_prompt(self, agent_spec: AgentSpec, context: dict) -> str:
        template = self.base_templates.get(agent_spec.role, self._default_template)

        # Render template with agent-specific variables
        prompt = template.format(
            name=agent_spec.name,
            role=agent_spec.role,
            capabilities="\n".join(f"- {cap}" for cap in agent_spec.capabilities),
            constraints="\n".join(f"- {constraint}" for constraint in agent_spec.constraints)
        )

        # Add shared context
        if agent_spec.shared_context:
            context_section = self._render_context(agent_spec.shared_context)
            prompt += f"\n\nContext:\n{context_section}"

        # Add shared components
        for component_name in context.get("required_components", []):
            if component_name in self.shared_components:
                prompt += f"\n\n{self.shared_components[component_name]}"

        return prompt

    def _render_context(self, context_data: dict) -> str:
        rendered = []
        for key, value in context_data.items():
            if isinstance(value, list):
                value = "\n".join(f"- {item}" for item in value)
            rendered.append(f"{key}: {value}")
        return "\n".join(rendered)

    def _default_template(self, **kwargs) -> str:
        return f"""You are {kwargs['name']}, a {kwargs['role']}.

Your capabilities:
{kwargs['constraints']}

Your constraints:
{kwargs['constraints']}

Focus on your assigned task and collaborate effectively with other agents.
"""

# Define Templates
generator = AgentPromptGenerator()

generator.register_template(
    "explorer",
    """You are {name}, a code exploration specialist.

Your role: {role}

Capabilities:
{capabilities}

Constraints:
{constraints}

Focus on:
- Understanding the codebase structure
- Finding relevant files and patterns
- Analyzing code quality and patterns
- Providing detailed findings

Return all file paths as absolute paths.
Communicate clearly without unnecessary technical jargon.
"""
)

generator.add_shared_component(
    "security_guidelines",
    """SECURITY GUIDELINES:
- Never execute code during exploration
- Don't modify files or system state
- Report potential security issues
- Validate assumptions before making claims
"""
)

generator.add_shared_component(
    "collaboration_protocol",
    """COLLABORATION PROTOCOL:
- Share findings with other agents
- Ask for clarification when needed
- Build on previous discoveries
- Update shared context as you learn
"""
)

# Usage Example
explorer_agent = AgentPromptGenerator.generate_agent_prompt(
    AgentSpec(
        name="Python Explorer",
        role="code exploration specialist",
        capabilities=["Python", "Django", "Flask", "SQLAlchemy"],
        constraints=["Read-only exploration", "No file modifications"],
        shared_context={
            "target_files": ["*.py", "requirements.txt"],
            "focus_areas": ["API design", "Database models", "Authentication"]
        }
    ),
    context={
        "required_components": ["security_guidelines", "collaboration_protocol"],
        "session_goals": ["Understand authentication flow", "Find security vulnerabilities"]
    }
)
```

## Pattern 5: Version Management and Evolution

### Problem
Prompt templates evolve over time, need to track changes and maintain compatibility.

### Solution
Version-controlled fragments with migration capabilities.

### Implementation

```python
import json
from datetime import datetime
from typing import Dict, List, Any

class VersionedPromptFragment:
    def __init__(self, name: str, version: str, content: str, changelog: str = ""):
        self.name = name
        self.version = version
        self.content = content
        self.changelog = changelog
        self.created_at = datetime.now()
        self.history = [(version, content, changelog, self.created_at)]

    def update(self, new_content: str, changelog: str):
        self.version = self._increment_version()
        self.content = new_content
        self.changelog = changelog
        self.created_at = datetime.now()
        self.history.append((self.version, new_content, changelog, self.created_at))

    def _increment_version(self) -> str:
        parts = self.version.split(".")
        if len(parts) == 2:
            major, minor = parts
            return f"{major}.{int(minor) + 1}"
        return self.version

    def get_version(self, version: str) -> str:
        for v, content, _, _ in self.history:
            if v == version:
                return content
        raise ValueError(f"Version {version} not found")

class PromptVersionManager:
    def __init__(self):
        self.fragments: Dict[str, VersionedPromptFragment] = {}
        self.dependencies: Dict[str, List[str]] = {}

    def add_fragment(self, fragment: VersionedPromptFragment):
        self.fragments[fragment.name] = fragment

    def create_prompt(self, fragment_versions: Dict[str, str] = None) -> str:
        """Create prompt using specified versions or latest"""
        fragments_to_use = fragment_versions or {}
        assembled = []

        # Sort by dependencies if needed
        ordered_fragments = self._order_fragments(fragments_to_use.keys())

        for fragment_name in ordered_fragments:
            if fragment_name in self.fragments:
                version = fragments_to_use.get(fragment_name, self.fragments[fragment_name].version)
                content = self.fragments[fragment_name].get_version(version)
                assembled.append(content)

        return "\n\n".join(assembled)

    def _order_fragments(self, fragment_names: List[str]) -> List[str]:
        """Simple dependency ordering - can be enhanced"""
        ordered = []
        remaining = set(fragment_names)

        while remaining:
            for fragment in remaining:
                deps = self.dependencies.get(fragment, [])
                if all(dep in ordered for dep in deps):
                    ordered.append(fragment)
                    remaining.remove(fragment)
                    break

        return ordered

    def export_changelog(self) -> str:
        """Export comprehensive changelog"""
        changelog = ["# Prompt Fragment Changelog\n"]

        for name, fragment in self.fragments.items():
            changelog.append(f"\n## {name}\n")
            for version, content, change_desc, date in fragment.history:
                changelog.append(f"### Version {version} ({date.strftime('%Y-%m-%d')})")
                changelog.append(f"{change_desc}\n")
                changelog.append(f"Content: {content[:100]}...\n")

        return "\n".join(changelog)

# Usage Example
manager = PromptVersionManager()

# Add initial fragments
manager.add_fragment(VersionedPromptFragment(
    name="system_role",
    version="1.0",
    content="You are ${ROLE}, a helpful AI assistant.",
    changelog="Initial version"
))

manager.add_fragment(VersionedPromptFragment(
    name="capabilities",
    version="1.0",
    content="You can help with ${TASK_TYPES}.",
    changelog="Initial version"
))

# Update a fragment
manager.fragments["system_role"].update(
    "You are ${ROLE}, a helpful AI assistant with expertise in ${DOMAIN}.",
    "Added domain specialization"
)

# Create prompt with specific versions
prompt_v1 = manager.create_prompt({
    "system_role": "1.0",
    "capabilities": "1.0"
})

prompt_v2 = manager.create_prompt({
    "system_role": "1.1",
    "capabilities": "1.0"
})
```

## Pattern 6: Performance Optimization

### Problem
Large prompt assemblies impact token usage and response time.

### Solution
Smart caching and minimal core + dynamic additions.

### Implementation

```python
import hashlib
from functools import lru_cache
from typing import Set, Dict, Any

class OptimizedPromptAssembler:
    def __init__(self):
        self.fragment_cache = {}
        self.assembly_cache = {}
        self.minimal_core = ""
        self.optional_fragments = {}

    def set_minimal_core(self, content: str):
        """Set the smallest possible base prompt"""
        self.minimal_core = content

    def add_optional_fragment(self, name: str, content: str, size_cost: int):
        """Add fragment with associated token cost"""
        self.optional_fragments[name] = {
            "content": content,
            "cost": size_cost,
            "hash": self._hash_content(content)
        }

    def assemble_optimized(self, requirements: Set[str], max_tokens: int = None) -> str:
        """Assemble prompt with size constraints"""
        cache_key = self._generate_cache_key(requirements, max_tokens)

        if cache_key in self.assembly_cache:
            return self.assembly_cache[cache_key]

        # Start with minimal core
        assembly = [self.minimal_core]
        current_cost = self._count_tokens(self.minimal_core)

        # Add required fragments in order of priority
        available_fragments = {name: data for name, data in self.optional_fragments.items()
                              if name in requirements}

        # Sort by efficiency (low cost, high value)
        sorted_fragments = sorted(available_fragments.items(),
                                key=lambda x: x[1]["cost"])

        for name, fragment_data in sorted_fragments:
            if max_tokens and current_cost + fragment_data["cost"] > max_tokens:
                continue  # Skip if over budget

            assembly.append(fragment_data["content"])
            current_cost += fragment_data["cost"]

        result = "\n\n".join(assembly)

        # Cache the result
        self.assembly_cache[cache_key] = result

        return result

    @lru_cache(maxsize=1000)
    def _count_tokens(self, content: str) -> int:
        """Cached token counting (replace with actual tokenizer)"""
        # Simplified token counting - use actual tokenizer in production
        return len(content.split()) * 1.3

    def _hash_content(self, content: str) -> str:
        """Generate hash for content comparison"""
        return hashlib.md5(content.encode()).hexdigest()

    def _generate_cache_key(self, requirements: Set[str], max_tokens: int = None) -> str:
        """Generate cache key for assembly"""
        req_str = ",".join(sorted(requirements))
        token_str = str(max_tokens) if max_tokens else "unlimited"
        return f"{req_str}|{token_str}"

    def get_assembly_stats(self, requirements: Set[str]) -> Dict[str, Any]:
        """Get statistics about the assembly"""
        stats = {
            "fragment_count": len(requirements),
            "total_cost": 0,
            "fragments": []
        }

        for name, data in self.optional_fragments.items():
            if name in requirements:
                stats["total_cost"] += data["cost"]
                stats["fragments"].append({
                    "name": name,
                    "cost": data["cost"],
                    "hash": data["hash"]
                })

        return stats

# Usage Example
assembler = OptimizedPromptAssembler()

# Set minimal core (most systems need this)
assembler.set_minimal_core("You are a helpful AI assistant.")

# Add optional fragments with costs
assembler.add_optional_fragment(
    "code_review",
    "You can perform detailed code reviews focusing on security, performance, and maintainability.",
    cost=50
)

assembler.add_optional_fragment(
    "testing_guidance",
    "You provide comprehensive testing strategies including unit, integration, and E2E testing.",
    cost=75
)

assembler.add_optional_fragment(
    "architecture_planning",
    "You help design scalable system architectures and recommend appropriate technologies.",
    cost=100
)

# Create optimized prompts
basic_assistant = assembler.assemble_optimized(
    requirements=set(),  # Just minimal core
    max_tokens=200
)

full_assistant = assembler.assemble_optimized(
    requirements={"code_review", "testing_guidance", "architecture_planning"},
    max_tokens=500
)

# Get assembly statistics
stats = assembler.get_assembly_stats({"code_review", "testing_guidance"})
print(f"Assembly stats: {stats}")
```

## Pattern 7: A/B Testing and Experimentation

### Problem
Need to test different prompt variations to optimize performance.

### Solution
Framework for prompt variation testing with metrics collection.

### Implementation

```python
import random
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict, List, Callable

@dataclass
class ExperimentVariant:
    name: str
    fragments: Dict[str, str]  # fragment_name -> version
    traffic_split: float = 0.5

class PromptExperiment:
    def __init__(self, name: str, variants: List[ExperimentVariant]):
        self.name = name
        self.variants = {v.name: v for v in variants}
        self.metrics: Dict[str, Dict] = {}

    def get_variant_for_user(self, user_id: str) -> str:
        """Simple hash-based variant assignment"""
        hash_val = hash(user_id) % 100
        cumulative_split = 0

        for variant_name, variant in self.variants.items():
            cumulative_split += variant.traffic_split * 100
            if hash_val < cumulative_split:
                return variant_name

        # Fallback to first variant
        return list(self.variants.keys())[0]

    def record_metric(self, user_id: str, metric_name: str, value: float):
        """Record a metric for a user"""
        variant = self.get_variant_for_user(user_id)
        if variant not in self.metrics:
            self.metrics[variant] = {}

        if metric_name not in self.metrics[variant]:
            self.metrics[variant][metric_name] = []

        self.metrics[variant][metric_name].append(value)

    def get_results(self) -> Dict[str, Dict]:
        """Calculate experiment results"""
        results = {}

        for variant_name, variant_metrics in self.metrics.items():
            results[variant_name] = {}

            for metric_name, values in variant_metrics.items():
                if values:
                    results[variant_name][metric_name] = {
                        "mean": sum(values) / len(values),
                        "count": len(values),
                        "min": min(values),
                        "max": max(values)
                    }

        return results

class PromptTestFramework:
    def __init__(self):
        self.experiments: Dict[str, PromptExperiment] = {}
        self.fragment_versions: Dict[str, Dict[str, str]] = {}

    def define_experiment(self, experiment: PromptExperiment):
        """Define a new A/B test"""
        self.experiments[experiment.name] = experiment

    def add_fragment_version(self, fragment_name: str, version: str, content: str):
        """Add a new version of a fragment"""
        if fragment_name not in self.fragment_versions:
            self.fragment_versions[fragment_name] = {}
        self.fragment_versions[fragment_name][version] = content

    def generate_prompt_for_user(self, user_id: str, experiment_name: str) -> str:
        """Generate prompt for user based on experiment assignment"""
        experiment = self.experiments[experiment_name]
        variant = experiment.get_variant_for_user(user_id)
        variant_data = experiment.variants[variant]

        # Assemble fragments for this variant
        fragments = []
        for fragment_name, version in variant_data.fragments.items():
            if fragment_name in self.fragment_versions:
                fragments.append(self.fragment_versions[fragment_name][version])

        return "\n\n".join(fragments)

    def record_user_feedback(self, user_id: str, experiment_name: str,
                           feedback_score: float, response_time: float):
        """Record user feedback metrics"""
        experiment = self.experiments[experiment_name]
        experiment.record_metric(user_id, "feedback_score", feedback_score)
        experiment.record_metric(user_id, "response_time", response_time)

# Usage Example
framework = PromptTestFramework()

# Define experiment variants
experiment = PromptExperiment(
    name="system_role_test",
    variants=[
        ExperimentVariant(
            name="friendly",
            fragments={"system_role": "friendly_v1"},
            traffic_split=0.5
        ),
        ExperimentVariant(
            name="professional",
            fragments={"system_role": "professional_v1"},
            traffic_split=0.5
        )
    ]
)

framework.define_experiment(experiment)

# Add fragment versions
framework.add_fragment_version(
    "system_role",
    "friendly_v1",
    "You are a friendly and encouraging AI assistant who provides helpful responses."
)

framework.add_fragment_version(
    "system_role",
    "professional_v1",
    "You are a professional AI assistant focused on delivering accurate and concise responses."
)

# Generate prompts for users
user1_prompt = framework.generate_prompt_for_user("user_123", "system_role_test")
user2_prompt = framework.generate_prompt_for_user("user_456", "system_role_test")

# Record feedback
framework.record_user_feedback("user_123", "system_role_test", 4.5, 1.2)
framework.record_user_feedback("user_456", "system_role_test", 3.8, 0.9)

# Get results
results = framework.experiments["system_role_test"].get_results()
print(f"Experiment results: {results}")
```

## Key Takeaways

These patterns demonstrate how to implement the core concepts from Claude Code's architecture:

1. **Modularity**: Break large prompts into manageable fragments
2. **Conditional Assembly**: Build prompts contextually
3. **Version Management**: Track changes and evolution
4. **Performance Optimization**: Minimize token usage
5. **Experimentation**: Test variations systematically

Each pattern can be used independently or combined to create sophisticated prompt engineering systems.

---

*These patterns are inspired by the Claude Code system prompt architecture and adapted for general use in AI system design.*
