# Claude Code System Prompt Architecture - Visual Diagram

## Overall System Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          CLAUDE CODE SESSION                                │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐  │
│  │                   MAIN SYSTEM PROMPT                                   │  │
│  │                    (2,852 tokens)                                     │  │
│  │                • Core Behavior & Policies                              │  │
│  │                • Security Guidelines                                   │  │
│  │                • Tool Usage Rules                                     │  │
│  │                • Template Variables                                    │  │
│  └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐  │
│  │              DYNAMIC CONTEXT ASSEMBLY                                  │  │
│  │                                                                   │  │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐            │  │
│  │  │ TOOL DESC.   │  │ AGENT PROMPTS│  │   SYSTEM     │            │  │
│  │  │  (~8K toks)  │  │  (~15K toks) │  │ REMINDERS    │            │  │
│  │  │              │  │              │  │  (~2K toks)  │            │  │
│  │  │  • ReadFile  │  │  • Explore   │  │              │            │  │
│  │  │  • Write     │  │  • Plan      │  │  • Plan Mode │            │  │
│  │  │  • Edit      │  │  • Task      │  │  • Re-entry  │            │  │
│  │  │  • Bash      │  │  • Security  │  │  • Subagent  │            │  │
│  │  │  • Task      │  │  • Review    │  │              │            │  │
│  │  │  • WebFetch  │  │  • Guide     │  │              │            │  │
│  │  │  • MCP       │  │  • Summary   │  │              │            │  │
│  │  └──────────────┘  └──────────────┘  └──────────────┘            │  │
│  └─────────────────────────────────────────────────────────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
                                │
                                ▼
                    ┌─────────────────────────┐
                    │    CLAUDE MODEL         │
                    │    (Anthropic Claude)   │
                    └─────────────────────────┘
```

## Tool Description Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     TOOL DESCRIPTIONS                           │
│                                                                 │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐              │
│  │   CORE      │  │  ADVANCED   │  │  SPECIAL    │              │
│  │   TOOLS     │  │   TOOLS     │  │   TOOLS     │              │
│  │             │  │             │  │             │              │
│  │ • ReadFile  │  │ • Task      │  │ • Computer  │              │
│  │   (439tk)  │  │   (1.2Ktk)  │  │   (161tk)  │              │
│  │             │  │             │  │             │              │
│  │ • Edit      │  │ • TodoWrite │  │ • Notebook  │              │
│  │   (278tk)  │  │   (2.1Ktk)  │  │   (121tk)  │              │
│  │             │  │             │  │             │              │
│  │ • Write     │  │ • PlanMode │  │ • LSP       │              │
│  │   (159tk)  │  │   (970tk)   │  │   (255tk)  │              │
│  │             │  │             │  │             │              │
│  │ • Glob      │  │ • Skill     │  │ • MCP       │              │
│  │   (122tk)  │  │   (444tk)   │  │   (477tk)  │              │
│  │             │  │             │  │             │              │
│  │ • Grep      │  │ • Bash      │  │             │              │
│  │   (300tk)  │  │   (1.1Ktk)  │  │             │              │
│  └─────────────┘  └─────────────┘  └─────────────┘              │
│                                                                 │
│  ┌─────────────┐  ┌─────────────┐                              │
│  │  INTERACT   │  │   WEB       │                              │
│  │   TOOLS     │  │   TOOLS     │                              │
│  │             │  │             │                              │
│  │ • AskUser   │  │ • WebFetch  │                              │
│  │   (194tk)   │  │   (265tk)   │                              │
│  │             │  │             │                              │
│  │ • WebSearch │  │             │                              │
│  │   (334tk)   │  │             │                              │
│  └─────────────┘  └─────────────┘                              │
└─────────────────────────────────────────────────────────────────┘
```

## Agent Prompt Ecosystem

```
┌─────────────────────────────────────────────────────────────────┐
│                    AGENT PROMPT ECOSYSTEM                        │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ CORE         │  │ CREATION     │  │ SLASH CMD    │          │
│  │ SUB-AGENTS   │  │ ASSISTANTS   │  │ (SKILLS)     │          │
│  │              │  │              │  │              │          │
│  │ • Explore    │  │ • Agent      │  │ • Security   │          │
│  │   (516tk)    │  │   Creation   │  │   Review     │          │
│  │              │  │   (1.1Ktk)   │  │   (2.6Ktk)   │          │
│  │ • Plan Mode  │  │              │  │              │          │
│  │   (633tk)    │  │ • CLAUDE.md  │  │ • PR Review  │          │
│  │              │  │   Creation   │  │   (243tk)   │          │
│  │ • Task Tool  │  │   (384tk)    │  │              │          │
│  │   (294tk)    │  │              │  │ • PR Comments│          │
│  │              │  │ • Status     │  │   (402tk)   │          │
│  │ • Extra      │  │   Line Setup │          │          │
│  │   Notes      │  │   (1.3Ktk)  │  │              │          │
│  │   (129tk)    │  │              │  │              │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ UTILITY      │  │  ANALYSIS    │  │ CONVERSATION │          │
│  │ AGENTS       │  │  AGENTS      │  │  AGENTS      │          │
│  │              │  │              │  │              │          │
│  │ • Claude     │  │ • Bash Cmd   │  │ • Summarize  │          │
│  │   Guide      │  │   Detection  │  │   (1.1Ktk)   │          │
│  │   (763tk)    │  │   (835tk)    │  │              │          │
│  │              │  │              │  │ • Session    │          │
│  │ • Session    │  │ • Bash Out   │  │   Search     │          │
│  │   Search     │  │   Summarize  │  │   (444tk)    │          │
│  │   (444tk)    │  │   (605tk)    │  │              │          │
│  │              │  │              │  │ • Title Gen   │          │
│  │ • Command    │  │ • User       │  │   (333tk)    │          │
│  │   Exec       │  │   Sentiment  │  │              │          │
│  │   (109tk)    │  │   (205tk)    │  │ • Notes      │          │
│  │              │  │              │  │   Template   │          │
│  │ • WebFetch   │  │              │  │   (292tk)    │          │
│  │   Summarize  │  │              │  │              │          │
│  │   (185tk)    │  │              │  │              │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└─────────────────────────────────────────────────────────────────┘
```

## Template Variable System

```
┌─────────────────────────────────────────────────────────────────┐
│                    TEMPLATE VARIABLES                           │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ ENVIRONMENT  │  │   TOOLS      │  │   AGENTS     │          │
│  │ VARIABLES    │  │  VARIABLES   │  │  VARIABLES   │          │
│  │              │  │              │  │              │          │
│  │ • OUTPUT_    │  │ • TASK_TOOL  │  │ • AGENT_TYPE │          │
│  │   STYLE      │  │ • BASH_TOOL  │  │   REGISTRY   │          │
│  │              │  │ • READ_TOOL  │  │              │          │
│  │ • SECURITY_  │  │ • WRITE_TOOL │  │ • AVAILABLE_ │          │
│  │   POLICY     │  │ • EDIT_TOOL  │  │   AGENTS     │          │
│  │              │  │              │  │              │          │
│  │ • AVAILABLE_ │  │ • WEBFETCH   │  │              │          │
│  │   TOOLS      │  │ • GREP_TOOL  │  │              │          │
│  │              │  │ • GLOB_TOOL  │  │              │          │
│  │ • TODO_TOOL  │  │              │  │              │          │
│  │ • ASKUSER    │  │              │  │              │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────────┐ │
│  │                INTERPOLATION SYNTAX                          │ │
│  │                                                             │ │
│  │  Simple:     ${VARIABLE_NAME}                               │ │
│  │  Conditional: ${VAR!==null?'true':'false'}                  │ │
│  │  Alternative: {{VARIABLE_NAME}}                            │ │
│  │                                                             │ │
│  │              EXAMPLE USAGE                                  │ │
│  │  ${OUTPUT_STYLE_CONFIG!==null?                             │ │
│  │    'according to your "Output Style"'                      │ │
│  │    :'with software engineering tasks.'}                   │ │
│  └─────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

## Dynamic Assembly Process

```
┌─────────────────────────────────────────────────────────────────┐
│                 PROMPT ASSEMBLY PIPELINE                         │
│                                                                 │
│  1. START: Base Environment Variables                          │
│     ┌─────────────────────────────────────┐                   │
│     │ • User Configuration                 │                   │
│     │ • Available Tools                    │                   │
│     │ • Agent Registry                     │                   │
│     │ • Version Information                 │                   │
│     └─────────────────────────────────────┘                   │
│                         │                                       │
│                         ▼                                       │
│  2. LOAD: Main System Prompt                                   │
│     ┌─────────────────────────────────────┐                   │
│     │ Core behavioral definitions          │                   │
│     │ Security policies                     │                   │
│     │ Template placeholders                 │                   │
│     └─────────────────────────────────────┘                   │
│                         │                                       │
│                         ▼                                       │
│  3. MERGE: Tool Descriptions (Conditional)                     │
│     ┌─────────────────────────────────────┐                   │
│     │ Based on available tools:           │                   │
│     │ • File operations if ReadFile exists │                   │
│     │ • Bash if shell access enabled       │                   │
│     │ • Web tools if network enabled       │                   │
│     └─────────────────────────────────────┘                   │
│                         │                                       │
│                         ▼                                       │
│  4. ADD: Relevant Agent Prompts (Contextual)                   │
│     ┌─────────────────────────────────────┐                   │
│     │ Based on session context:           │                   │
│     │ • Explore if searching required     │                   │
│     │ • Plan mode if planning initiated    │                   │
│     │ • Security review if requested       │                   │
│     └─────────────────────────────────────┘                   │
│                         │                                       │
│                         ▼                                       │
│  5. INJECT: Template Variables                                  │
│     ┌─────────────────────────────────────┐                   │
│     │ Replace all template variables:      │                   │
│     │ • ${TOOL_NAME} → actual tool names  │                   │
│     │ • ${AGENT_REGISTRY} → available     │                   │
│     │ • ${CONDITIONS} → evaluate & insert │                   │
│     └─────────────────────────────────────┘                   │
│                         │                                       │
│                         ▼                                       │
│  6. RESULT: Complete Context for Claude Model                   │
│     ┌─────────────────────────────────────┐                   │
│     │ Full assembled system prompt         │                   │
│     │ (~40K tokens total)                 │                   │
│     │ Optimized for current session        │                   │
│     └─────────────────────────────────────┘                   │
└─────────────────────────────────────────────────────────────────┘
```

## Version Control & Updates

```
┌─────────────────────────────────────────────────────────────────┐
│                    UPDATE WORKFLOW                              │
│                                                                 │
│  ┌──────────────┐              ┌──────────────┐                 │
│  │   NPM        │              │   GITHUB     │                 │
│  │  PACKAGE     │              │  REPOSITORY  │                 │
│  │              │              │              │                 │
│  │ • Release    │────────────▶│ • Webhook    │                 │
│  │   v2.1.1     │  Trigger     │ • Detection  │                 │
│  │   (Jan 7)    │              │              │                 │
│  └──────────────┘              └──────┬───────┘                 │
│                                        │                         │
│                                        ▼                         │
│                              ┌──────────────────┐                │
│                              │  EXTRACTION      │                │
│                              │     SCRIPT       │                │
│                              │                  │                │
│                              │ • download pkg   │                │
│                              │ • parse JS       │                │
│                              │ • extract prompts│                │
│                              │ • count tokens   │                │
│                              └────────┬─────────┘                │
│                                        │                         │
│                                        ▼                         │
│                              ┌──────────────────┐                │
│                              │   GENERATION     │                │
│                              │                  │                │
│                              │ • write .md      │                │
│                              │ • update README  │                │
│                              │ • update changelog│                │
│                              │ • commit changes  │                │
│                              └────────┬─────────┘                │
│                                        │                         │
│                                        ▼                         │
│                              ┌──────────────────┐                │
│                              │    NOTIFICATION  │                │
│                              │                  │                │
│                              │ • @PiebaldAI     │                │
│                              │ • Discord        │                │
│                              │ • GitHub release │                │
│                              └──────────────────┘                │
└─────────────────────────────────────────────────────────────────┘
```

## Integration Ecosystem

```
┌─────────────────────────────────────────────────────────────────┐
│                    PIEBALD INTEGRATION                          │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │  TWEAKCC     │  │   PIEBALD    │  │   COMMUNITY  │          │
│  │              │  │   PLATFORM   │  │              │          │
│  │ • Customize  │  │              │  │ • GitHub     │          │
│  │   prompts    │  │ • AI Dev     │  │   Stars      │          │
│  │              │  │   Experience │  │ • Issues     │          │
│  │ • Patch      │  │              │  │ • PRs        │          │
│  │   install    │  │ • Enhanced   │  │              │          │
│  │              │  │   workflows  │  │ • Feedback   │          │
│  │ • Diff &     │  │              │  │              │          │
│  │   merge      │  │ • Real-time  │  │ • Contri-    │          │
│  │              │  │   sync       │  │   butions    │          │
│  │ • Version    │  │              │  │              │          │
│  │   control    │  │              │  │              │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└─────────────────────────────────────────────────────────────────┘
```

## Token Distribution Summary

```
┌─────────────────────────────────────────────────────────────────┐
│                    TOKEN DISTRIBUTION                           │
│                                                                 │
│  Total System Prompts: ~40,000 tokens                          │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────────┐ │
│  │  Agent Prompts: ~15,000 tokens (37.5%)                     │ │
│  │  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━  │ │
│  │                                                             │ │
│  │  Tool Descriptions: ~8,000 tokens (20%)                    │ │
│  │  ━━━━━━━━━━━━━━━                                            │ │
│  │                                                             │ │
│  │  System Prompts: ~5,000 tokens (12.5%)                     │ │
│  │  ━━━━━━━━━━                                                 │ │
│  │                                                             │ │
│  │  System Reminders: ~2,000 tokens (5%)                      │ │
│  │  ━━                                                         │ │
│  │                                                             │ │
│  │  Other Utilities: ~10,000 tokens (25%)                     │ │
│  │  ━━━━━━━━━━━━━━━━━━━━━━━━━                                 │ │
│  └─────────────────────────────────────────────────────────────┘ │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────────┐ │
│  │  Individual Prompt Sizes:                                   │ │
│  │                                                             │ │
│  │  Largest: TodoWrite Tool Desc. (2,167 tokens)               │ │
│  │  Security Review Agent (2,610 tokens)                       │ │
│  │  Status Line Setup Agent (1,350 tokens)                    │ │
│  │  MCP CLI System Prompt (1,335 tokens)                      │ │
│  │                                                             │ │
│  │  Smallest: Write Tool Desc. (159 tokens)                   │ │
│  │  Command Exec Specialist (109 tokens)                      │ │
│  │  Agent Hook (133 tokens)                                   │ │
│  └─────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

---

*This visual diagram complements the detailed architecture documentation and shows the relationships between all components of the Claude Code system prompt architecture.*
