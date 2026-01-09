# Claude Code System Prompts: Architecture Analysis

## Executive Summary

The Claude Code system prompt architecture represents a sophisticated **modular prompt engineering** approach where a monolithic system prompt is decomposed into 40+ independent, reusable fragments that can be conditionally assembled based on context, configuration, and environment.

This repository from Piebald AI documents the extracted system prompts from Claude Code v2.1.1, providing unprecedented insight into how Anthropic has architected a maintainable, scalable prompt system for a complex AI developer tool.

## Key Architectural Insights

### 1. **Massive Scale**: 40+ Modular Components

Rather than a single 3000-token system prompt, Claude Code uses:
- **40+ separate prompt fragments** ranging from 95 tokens to 2610 tokens
- **Conditional assembly** based on environment and configuration
- **Version tracking** with changelog across 60+ versions
- **Automated extraction** from compiled JavaScript bundles

### 2. **Four-Tier Categorization System**

```
Claude Code System Prompts
├── Agent Prompts (20+ fragments)
│   ├── Sub-agents (Explore, Plan, Task)
│   ├── Creation Assistants (Agent creation, CLAUDE.md, Status line)
│   ├── Slash commands (/review-pr, /security-review)
│   └── Utilities (Summarization, sentiment analysis, webfetch)
├── System Prompt (Core behavioral definitions)
│   ├── Main system prompt (2852 tokens)
│   ├── Learning mode
│   ├── Security policies
│   └── Chrome browser integration
├── System Reminders (Contextual overlays)
│   ├── Plan mode reminders
│   └── State-specific messaging
└── Builtin Tool Descriptions (API documentation)
    ├── Core tools (Bash, Read, Edit, Write)
    ├── Advanced tools (Task, Skill, TodoWrite)
    └── Additional notes and variations
```

### 3. **Sophisticated Variable Interpolation**

Each prompt fragment contains **metadata headers** declaring required variables:

```markdown
<!--
name: 'System Prompt: Main system prompt'
description: Core system prompt for Claude Code defining behavior, tone, and tool usage policies
ccVersion: 2.0.77
variables:
  - OUTPUT_STYLE_CONFIG
  - SECURITY_POLICY
  - TASK_TOOL_NAME
  - AVAILABLE_TOOLS_SET
  - ...
-->
```

**Variable Types:**
- **Dynamic values**: `${TASK_TOOL_NAME}` → "Task"
- **Configuration objects**: `${OUTPUT_STYLE_CONFIG!==null?'according to your "Output Style" below...'}`
- **Conditional blocks**: `${AGENT_COUNT_IS_GREATER_THAN_ZERO>1?`Multi-agent content`:""}`
- **Complex conditionals**: `${SYSTEM_REMINDER.planExists?`Plan exists content`:`No plan content`}`

### 4. **Conditional Assembly Pattern**

The most sophisticated aspect is **contextual prompt construction**:

#### Example: Plan Mode Assembly
```javascript
// Pseudo-code showing how fragments assemble
function buildPlanModePrompt(context) {
  let prompt = "";

  // Always include base system prompt
  prompt += fragments.mainSystemPrompt;

  // Add plan mode reminder if in plan mode
  if (context.planModeActive) {
    prompt += fragments.planModeReminder;
  }

  // Include agent-specific tool descriptions
  prompt += fragments.taskToolDescription;
  prompt += fragments.askUserQuestionToolDescription;

  // Add conditional sections based on available agents
  if (context.availableAgents.includes("explore")) {
    prompt += fragments.exploreAgentPrompt;
  }

  return prompt;
}
```

#### Example: Variable Interpolation in Main System Prompt
```markdown
${OUTPUT_STYLE_CONFIG!==null?'according to your "Output Style" below, which describes how you should respond to user queries.':"with software engineering tasks."} Use the instructions below and the tools available to you to assist the user.

${SECURITY_POLICY}

# Task Management
${CLAUDE_CODE_GUIDE_SUBAGENT_TYPE.has(BASH_TOOL_NAME.name)?`
You have access to the ${BASH_TOOL_NAME.name} tools to help you manage and plan tasks...
`:""}
```

### 5. **Token Efficiency Strategy**

- **Reusable fragments**: Tool descriptions used across multiple contexts
- **Conditional inclusion**: Only load what context requires
- **Smart defaults**: Minimal base prompt + optional enhancements
- **Version compatibility**: Prompts evolve without breaking existing fragments

## Fragmentation Patterns Analysis

### Pattern 1: **Functional Decomposition**
Each tool, agent, or capability gets its own fragment:
- `tool-description-bash.md` (1086 tokens) - Complete Bash tool documentation
- `agent-prompt-explore.md` (516 tokens) - File search specialist behavior
- `system-prompt-learning-mode.md` (1042 tokens) - Educational interaction mode

### Pattern 2: **Contextual Splitting**
Similar functionality split by context:
- `tool-description-exitplanmode.md` (342 tokens) - Base description
- `tool-description-exitplanmode-v2.md` (447 tokens) - Enhanced version
- `tool-description-exitplanmode-v2-additional-notes.md` - Context-specific notes

### Pattern 3: **Policy Granularity**
Security and behavioral policies as separate fragments:
- `system-prompt-censoring-assistance-with-malicious-activities.md` (98 tokens)
- Embedded security policy variable in main prompt
- Git commit/PR creation instructions as separate fragment

### Pattern 4: **State-Specific Reminders**
System reminders for different operational states:
- `system-reminder-plan-mode-is-active.md` (1330 tokens)
- `system-reminder-plan-mode-re-entry.md` (236 tokens)
- `system-reminder-plan-mode-is-active-for-subagents.md` (310 tokens)

## Combination Mechanisms

### 1. **Static Concatenation**
Simple string joining for sequential content:
```javascript
// From updatePrompts.js reconstructPrompt function
function reconstructPrompt(prompt) {
  if (prompt.pieces.length === 0) return '';
  if (prompt.pieces.length === 1) return prompt.pieces[0];

  let result = '';
  let identifierIndex = 0;

  for (let i = 0; i < prompt.pieces.length; i++) {
    result += prompt.pieces[i];

    // Add variable name between pieces
    if (i < prompt.pieces.length - 1 && identifierIndex < prompt.identifiers.length) {
      const identifierId = prompt.identifiers[identifierIndex].toString();
      const variableName = prompt.identifierMap[identifierId];
      if (variableName) {
        result += variableName;
      }
      identifierIndex++;
    }
  }

  return result;
}
```

### 2. **Variable Substitution**
Three-tier variable system:
- **Identifiers**: Numeric references in extracted JSON
- **Identifier Map**: Maps IDs to variable names
- **Runtime Values**: Actual values substituted at runtime

### 3. **Conditional Logic**
Template conditional syntax:
- **Ternary**: `${condition?`true-value`:""}`
- **Property access**: `${SYSTEM_REMINDER.planExists?...}`
- **Comparison**: `${AGENT_COUNT_IS_GREATER_THAN_ZERO>1?...}`

### 4. **Categorized Organization**
Automatic categorization in README generation:
```javascript
function categorizePrompt(name) {
  if (name.startsWith('Agent Prompt: ')) {
    // Further subcategorize by function
  } else if (name.startsWith('System Prompt: ')) {
    // Handle system prompts
  } else if (name.startsWith('Tool Description: ')) {
    // Handle tool descriptions
  }
}
```

## Technical Implementation Details

### Extraction Process
1. **Source**: Compiled JavaScript bundle from `@anthropic-ai/claude-code` npm package
2. **Method**: Automated extraction script (`tools/updatePrompts.js`)
3. **Output**: JSON with prompt pieces, identifiers, and metadata
4. **Processing**: Reconstruction, token counting, categorization

### File Structure
```
system-prompts/
├── agent-prompt-[name].md          # Agent behaviors
├── system-prompt-[name].md         # Core system behaviors
├── system-reminder-[name].md       # Contextual overlays
├── tool-description-[name].md       # Tool API documentation
└── [additional notes variants]     # Specialized contexts
```

### Version Management
- **60+ versions** tracked since v2.0.14
- **Token counts** for each fragment across versions
- **Change tracking** with detailed changelog
- **Automated updates** via npm release monitoring

## Architectural Benefits

### 1. **Maintainability**
- Isolate changes to specific functionality
- Test fragments independently
- Version control at fragment level
- Clear ownership boundaries

### 2. **Scalability**
- Add new agents without modifying core prompts
- Expand tool descriptions independently
- Create specialized contexts easily
- Reuse fragments across features

### 3. **Configuration**
- Environment-specific assembly
- Feature flag support
- A/B testing capabilities
- User preference integration

### 4. **Performance**
- Conditional loading reduces token usage
- Cache fragments separately
- Parallel processing of independent fragments
- Smart defaults minimize base token count

### 5. **Developer Experience**
- Clear documentation for each tool/agent
- Version tracking shows evolution
- Automated token counting
- Git-friendly diffs

## Implications for AI System Design

This architecture demonstrates several key principles for large-scale AI systems:

1. **Modularity Over Monoliths**: Break complex behaviors into composable pieces
2. **Context-Aware Assembly**: Build prompts dynamically based on runtime context
3. **Metadata-Rich Fragments**: Include sufficient context for each piece
4. **Version-Conscious Engineering**: Plan for evolution and backward compatibility
5. **Developer Tooling**: Invest in extraction, analysis, and management tools

## Tools and Ecosystem

### Primary Tool: `tweakcc`
- **Purpose**: Customize Claude Code prompts locally
- **Mechanism**: Patches exact strings in npm/binary installations
- **Features**: Individual file customization, diffing, conflict management
- **Connection**: Works with same extracted fragments as this repository

### Supporting Tools
- **updatePrompts.js**: Extraction and processing script
- **Token counting API**: Anthropic's official token counter
- **npm integration**: Automated release detection
- **README generation**: Categorized documentation builder

## Future Evolution Patterns

Based on changelog analysis, the system evolves through:

1. **Feature Addition**: New agents, tools, capabilities
2. **Policy Refinement**: Security, behavior, interaction changes
3. **Tool Enhancement**: Improved descriptions, additional parameters
4. **Performance Optimization**: Token reduction, conditional logic
5. **User Experience**: Better guidance, clearer instructions

## Conclusion

The Claude Code system prompt architecture represents a mature approach to managing complexity in AI systems. By decomposing a monolithic prompt into 40+ modular fragments with sophisticated conditional assembly, Anthropic has created a system that is:

- **Maintainable**: Changes isolated to specific fragments
- **Scalable**: Easy to add new capabilities
- **Configurable**: Context-aware prompt assembly
- **Observable**: Comprehensive version tracking and analysis
- **Developer-Friendly**: Clear tools and documentation

This pattern provides a blueprint for other complex AI systems requiring sophisticated behavioral control, extensive tool integration, and multi-agent coordination.

---

*Analysis based on Claude Code System Prompts repository v2.1.1 by Piebald AI*
