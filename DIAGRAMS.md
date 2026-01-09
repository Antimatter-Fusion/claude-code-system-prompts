# Claude Code System Prompts: Visual Architecture Diagrams

## 1. Overall System Architecture

```mermaid
graph TB
    A[Claude Code npm Package] --> B[Compiled JavaScript Bundle]
    B --> C[Extraction Process]
    C --> D[JSON Prompt Data]

    D --> E[updatePrompts.js Script]
    E --> F[40+ Markdown Fragments]

    F --> G[Repository Structure]
    G --> H[Agent Prompts]
    G --> I[System Prompts]
    G --> J[System Reminders]
    G --> K[Tool Descriptions]

    H --> L[Sub-agents<br/>Explore, Plan, Task]
    H --> M[Creation Assistants<br/>Agent creation, CLAUDE.md]
    H --> N[Slash Commands<br/>/review-pr, /security-review]
    H --> O[Utilities<br/>Summarization, Analysis]

    I --> P[Main System Prompt<br/>2852 tokens]
    I --> Q[Learning Mode<br/>1042 tokens]
    I --> R[Security Policies<br/>98 tokens]

    J --> S[Plan Mode Reminders<br/>1330 tokens]
    J --> T[State-specific Overlays<br/>236-1330 tokens]

    K --> U[Core Tools<br/>Bash, Read, Edit]
    K --> V[Advanced Tools<br/>Task, Skill, TodoWrite]
    K --> W[Additional Notes<br/>Git, Sandbox, etc.]

    F --> X[tweakcc Customization]
    X --> Y[Local Patches]
    Y --> Z[Modified Claude Code]
```

## 2. Prompt Fragmentation Patterns

```mermaid
mindmap
  root((Claude Code Prompts))
    Functional Decomposition
      Tool-Specific
        Bash Tool (1086t)
        Task Tool (1210t)
        TodoWrite (2167t)
      Agent-Specific
        Explore Agent (516t)
        Plan Agent (633t)
        Security Review (2610t)

    Contextual Splitting
      Version Variants
        ExitPlanMode v1 (342t)
        ExitPlanMode v2 (447t)
      State-Specific
        Plan Mode Active (1330t)
        Plan Mode Re-entry (236t)
        Plan Mode Subagents (310t)

    Policy Granularity
      Security Policies
        Malicious Activities (98t)
        Security Testing (embedded)
      Behavioral Rules
        Git/PR Instructions (1498t)
        Output Style (conditional)

    Capability Modules
      Chrome Integration
        Browser MCP (158t)
        Chrome Automation (758t)
      Learning System
        Learning Mode (1042t)
        Insights (142t)
        Claude Guide (763t)
```

## 3. Dynamic Combination Flow

```mermaid
flowchart TD
    A[Claude Code Session Start] --> B{Determine Context}
    B --> C[Environment Detection]
    B --> D[User Configuration]
    B --> E[Feature Flags]

    C --> F[Base Assembly]
    D --> F
    E --> F

    F --> G[Core Fragment Selection]
    G --> H[Main System Prompt<br/>2852 tokens]
    G --> I[Security Policy<br/>98 tokens]

    H --> J[Conditional Additions]
    I --> J

    J --> K{Tool Availability?}
    K -->|Bash Available| L[Bash Tool Description<br/>1086 tokens]
    K -->|Task Available| M[Task Tool Description<br/>1210 tokens]
    K -->|TodoWrite Available| N[TodoWrite Tool Description<br/>2167 tokens]

    J --> O{Agent Context?}
    O -->|Plan Mode| P[Plan Mode Reminder<br/>1330 tokens]
    O -->|Explore Task| Q[Explore Agent Prompt<br/>516 tokens]
    O -->|Security Review| R[Security Review Agent<br/>2610 tokens]

    J --> S{User Configuration?}
    S -->|Learning Mode| T[Learning Mode Prompt<br/>1042 tokens]
    S -->|Custom Style| U[Output Style Config<br/>conditional]

    L --> V[Final Prompt Assembly]
    M --> V
    N --> V
    P --> V
    Q --> V
    R --> V
    T --> V
    U --> V

    V --> W[Runtime Variable Substitution]
    W --> X[Claude Model Input]
```

## 4. Variable Interpolation System

```mermaid
graph LR
    A[Fragment Template] --> B[Variable Detection]
    B --> C[Variable Resolution]

    C --> D[Simple Substitution<br/>${TASK_TOOL_NAME}]
    C --> E[Conditional Logic<br/>${CONDITION?true:false}]
    C --> F[Property Access<br/>${SYSTEM_REMINDER.planExists}]
    C --> G[Complex Expression<br/>${AGENT_COUNT>1?content:""}]

    D --> H[Runtime Assembly]
    E --> H
    F --> H
    G --> H

    H --> I[Final Prompt]

    subgraph "Example Transformations"
        J["${TASK_TOOL_NAME}"] --> K["Task"]
        L["${OUTPUT_STYLE_CONFIG!==null?'according to...':''}"] --> M["according to your Output Style..."]
        N["${SYSTEM_REMINDER.planExists?'Plan exists':'No plan'}"] --> O["Plan exists"]
        P["${AGENT_COUNT>1?'Multi-agent content':''}"] --> Q["Multi-agent content"]
    end
```

## 5. Token Count Distribution

```mermaid
pie title Token Distribution Across Fragments
    "TodoWrite Tool" : 2167
    "Main System Prompt" : 2852
    "Task Tool" : 1210
    "Status Line Setup" : 1350
    "Bash Tool" : 1086
    "Learning Mode" : 1042
    "Security Review Agent" : 2610
    "Plan Mode Reminder" : 1330
    "MCP CLI" : 1335
    "Session Notes Update" : 756
    "Chrome Automation" : 758
    "Agent Creation Architect" : 1110
    "Conversation Summarization" : 1121
    "Other 30+ Fragments" : 15000
```

## 6. Version Evolution Pattern

```mermaid
timeline
    title Claude Code Prompt Evolution (v2.0.14 → v2.1.1)

    v2.0.14 : Initial Fragmentation
             : Basic Tool Descriptions
             : Simple Agent Prompts

    v2.0.70 : Major Feature Expansion
             : +MCPSearch Tool
             : +TeammateTool
             : +Delegate Mode
             : +2283 tokens

    v2.0.73 : Architecture Refinement
             : +Prompt Suggestion Generator v2
             : +LSP Operations
             : Merge SlashCommand → Skill
             : +91 tokens

    v2.0.74 : Simplification Pass
             : Remove Delegate Mode
             : Remove Team Coordination
             : Remove TaskList/TaskUpdate
             : -1693 tokens

    v2.0.77 : Current State
             : +Command Execution Specialist
             : +Plan Verification Agent
             : +Extra Task Notes
             : -128 tokens

    v2.1.0 : Stable State
           : No Prompt Changes
           : Token Optimization
```

## 7. Fragment Interdependency Map

```mermaid
graph TD
    A[Main System Prompt] --> B[Used in All Contexts]
    A --> C[Variables: OUTPUT_STYLE_CONFIG]
    A --> D[Variables: SECURITY_POLICY]

    E[Tool Descriptions] --> F[Referenced by Main Prompt]
    F --> G[${TASK_TOOL_NAME}]
    F --> H[${BASH_TOOL_NAME}]
    F --> I[${READ_TOOL_NAME}]

    J[Agent Prompts] --> K[Spawned Conditionally]
    K --> L[Explore: ${GLOB_TOOL_NAME}]
    K --> M[Plan: ${ASK_USER_QUESTION_TOOL_NAME}]
    K --> N[Task: ${SKILL_TOOL_NAME}]

    O[System Reminders] --> P[Override Base Behavior]
    P --> Q[Plan Mode: Restricts Editing]
    P --> R[Learning Mode: Adds Insights]

    S[Shared Components] --> T[Security Policies]
    T --> U[Embedded in Multiple Fragments]
    V[Git/PR Instructions]
    V --> W[Used in Bash Tool + Multiple Agents]
```

## 8. Customization Workflow

```mermaid
graph LR
    A[Existing Fragment] --> B[Extract with tweakcc]
    B --> C[Local Markdown File]
    C --> D[Modify Content]
    D --> E[Apply Patch]
    E --> F[Modified Installation]
    F --> G[Custom Behavior]

    H[New Fragment] --> I[Create Markdown]
    I --> J[Add to tweakcc]
    J --> K[Patch Installation]
    K --> L[Extended Functionality]

    M[Version Sync] --> N[Detect Upstream Changes]
    N --> O[Show Diff]
    O --> P{Merge Conflict?}
    P -->|Yes| Q[Manual Resolution]
    P -->|No| R[Auto-merge]
    Q --> S[Updated Installation]
    R --> S
```

## 9. Conditional Assembly Examples

### Example 1: Plan Mode Assembly
```mermaid
flowchart TD
    A[User Enters Plan Mode] --> B[Load Base Prompts]
    B --> C[Main System Prompt]
    B --> D[Security Policy]

    C --> E[Add Plan Mode Reminder]
    D --> E
    E --> F[Restrict Editing]

    F --> G[Load Agent Tools]
    G --> H[Task Tool Description]
    G --> I[AskUserQuestion Tool]

    H --> J[Spawn Explore Agent]
    I --> J
    J --> K[Load Explore Prompt]

    K --> L[Final Plan Mode Assembly]
    L --> M[Ready for Planning]

    subgraph "Conditional Logic"
        N[${SYSTEM_REMINDER.planExists?`<p>Plan exists</p>`:`<p>No plan</p>`]
        O[${AGENT_COUNT>1?`Multi-agent content`:``}]
        P[${CLAUDE_CODE_GUIDE_SUBAGENT_TYPE.has(BASH_TOOL_NAME)?`Todo guidance`:``}]
    end

    E --> N
    J --> O
    J --> P
```

### Example 2: Tool-Specific Assembly
```mermaid
flowchart TD
    A[User Uses Bash Tool] --> B[Load Bash Description]
    B --> C[Core Tool Info]
    C --> D[Security Guidelines]

    D --> E{Additional Context?}
    E -->|Git Operations| F[Git/PR Instructions]
    E -->|Sandbox Environment| G[Sandbox Notes]

    F --> H[Final Bash Assembly]
    G --> H

    H --> I[Runtime Variables]
    I --> J[${CUSTOM_TIMEOUT_MS()}]
    I --> K[${MAX_TIMEOUT_MS()}]
    I --> L[${BASH_TOOL_NAME}]

    J --> M[Functional Bash Tool]
    K --> M
    L --> M
```

## 10. Performance Optimization Strategy

```mermaid
graph TB
    A[Base Prompt] --> B[Minimal Core<br/>~1000 tokens]
    B --> C[Conditional Loading]

    C --> D[Environment Detection]
    C --> E[User Preferences]
    C --> F[Feature Flags]

    D --> G{Tools Available?}
    E --> G
    F --> G

    G -->|Load Only Needed| H[Tool Descriptions<br/>500-2000 tokens each]
    G -->|Skip Unused| I[Better Performance]

    G --> J{Agents Context?}
    J -->|Spawn Agents| K[Agent Prompts<br/>400-2500 tokens]
    J -->|No Agents| I

    G --> L{Mode Specific?}
    L -->|Plan Mode| M[Plan Reminders<br/>1300 tokens]
    L -->|Learning Mode| N[Learning Content<br/>1000 tokens]
    L -->|Standard| I

    I --> O[Optimized Assembly]
    M --> O
    N --> O
    H --> O
    K --> O

    O --> P[Runtime Performance]
```

---

*These diagrams illustrate the sophisticated architecture underlying Claude Code's modular prompt system. Each visualization shows different aspects of how 40+ fragments are managed, assembled, and customized.*
