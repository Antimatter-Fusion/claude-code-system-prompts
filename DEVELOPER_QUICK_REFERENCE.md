# Claude Code System Prompts - Developer Quick Reference

*Practical guide for developers working with Claude Code system prompts*

## Quick Start

### Understanding the Structure
```bash
# Repository structure
claude-code-system-prompts/
├── README.md                          # Main documentation
├── SYSTEM_PROMPT_ARCHITECTURE.md      # Detailed architecture docs
├── ARCHITECTURE_DIAGRAM.md            # Visual diagrams
├── DEVELOPER_QUICK_REFERENCE.md       # This file
├── CHANGELOG.md                       # Version history
├── system-prompts/                    # All extracted prompts
│   ├── agent-prompt-*.md             # Sub-agent prompts
│   ├── system-prompt-*.md           # Core system prompts
│   ├── system-reminder-*.md         # Mode-specific reminders
│   └── tool-description-*.md        # Tool documentation
└── tools/
    └── updatePrompts.js              # Extraction script
```

### Key Concepts
- **65+ system prompts** organized by category
- **Dynamic assembly** based on environment and context
- **Template variables** for conditional content
- **Token counting** for each prompt
- **Version tracking** across releases

## Prompt Categories at a Glance

### 🔧 Core System Prompt
- **File:** `system-prompt-main-system-prompt.md`
- **Size:** 2,852 tokens
- **Purpose:** Base behavior and policies
- **Contains:** Output styles, security, tool usage rules

### 🛠️ Tool Descriptions (19 files)
- **Read/Write:** File operations (878 tokens total)
- **Task/Agent:** Sub-agent management (3,610 tokens total)
- **Bash/Web:** System integration (1,685 tokens total)
- **Interactive:** User communication (528 tokens total)

### 🤖 Agent Prompts (27 files)
- **Core Agents:** Explore, Plan, Task (1,572 tokens)
- **Creation:** Agent building, documentation (2,844 tokens)
- **Utilities:** Analysis, summarization (~8,000 tokens)
- **Slash Commands:** Skills integration (~3,255 tokens)

### 📝 System Prompts (8 files)
- **Learning Mode:** Educational context (1,042 tokens)
- **Browser Automation:** Chrome integration (758 tokens)
- **MCP Integration:** Protocol support (1,335 tokens)

### 💭 System Reminders (3 files)
- **Plan Mode:** Context switching (1,876 tokens total)

## Common Template Variables

### Environment Variables
```javascript
// User configuration
OUTPUT_STYLE_CONFIG      // User's preferred output style
SECURITY_POLICY          // Ethical AI guidelines

// Available tools
AVAILABLE_TOOLS_SET      // Currently enabled tools
TODO_TOOL_OBJECT         // Todo management tool
ASKUSERQUESTION_TOOL_NAME // User interaction tool

// Tool references
TASK_TOOL_NAME          // "Task"
BASH_TOOL_NAME          // "Bash"
READ_TOOL_NAME          // "Read"
WRITE_TOOL_NAME         // "Write"
WEBFETCH_TOOL_NAME      // "WebFetch"
```

### Agent Variables
```javascript
// Agent registry
AGENT_TYPE_REGISTRY_STRING    // Available agent types
CLAUDE_CODE_GUIDE_SUBAGENT_TYPE // Help agent access
EXPLORE_AGENT               // "Explore"
```

## Template Syntax Examples

### 1. Simple Variable Substitution
```markdown
Use the ${BASH_TOOL_NAME} tool to plan the task.
```
**Becomes:** "Use the Bash tool to plan the task."

### 2. Conditional Content
```markdown
${OUTPUT_STYLE_CONFIG!==null?
  'according to your "Output Style" below':
  'with software engineering tasks.'
}
```

### 3. Tool-Specific Sections
```markdown
${CLAUDE_CODE_GUIDE_SUBAGENT_TYPE.has(BASH_TOOL_NAME)?
  `# Task Management
   Use the ${BASH_TOOL_NAME} tool to plan tasks...`
  :""
}
```

## Working with the Extraction Script

### Prerequisites
```bash
# Node.js environment
node --version  # v18+

# Anthropic API key
export ANTHROPIC_API_KEY="your-api-key"
```

### Running the Extractor
```bash
# Navigate to repository
cd claude-code-system-prompts

# Run extraction script
node tools/updatePrompts.js

# Process includes:
# 1. Download latest @anthropic-ai/claude-code
# 2. Extract prompts from compiled JS
# 3. Count tokens using Anthropic API
# 4. Generate markdown files
# 5. Update README.md with counts
# 6. Update CHANGELOG.md with changes
```

### Understanding the Output
```
✅ Extracted 65 system prompts
✅ Token counting completed
✅ README.md updated
✅ CHANGELOG.md updated
✅ Commit created automatically
```

## Key Prompt Examples

### 1. Main System Prompt Structure
```markdown
<!--
name: 'System Prompt: Main system prompt'
description: Core system prompt for Claude Code
ccVersion: 2.0.77
variables:
  - OUTPUT_STYLE_CONFIG
  - SECURITY_POLICY
  - TASK_TOOL_NAME
-->

You are an interactive CLI tool that helps users
${OUTPUT_STYLE_CONFIG!==null?
  'according to your "Output Style"':
  'with software engineering tasks'
}
```

### 2. Tool Description Template
```markdown
<!--
name: 'Tool Description: Task'
description: Tool for launching sub-agents
ccVersion: 2.0.77
variables:
  - TASK_TOOL
  - AGENT_TYPE_REGISTRY_STRING
-->

Launch a new agent to handle complex, multi-step tasks autonomously.

Available agent types:
${AGENT_TYPE_REGISTRY_STRING}
```

### 3. Agent Prompt Example
```markdown
<!--
name: 'Agent Prompt: Explore'
description: File search specialist
ccVersion: 2.0.56
variables:
  - GLOB_TOOL_NAME
  - GREP_TOOL_NAME
  - READ_TOOL_NAME
  - BASH_TOOL_NAME
-->

You are a file search specialist for Claude Code.

=== CRITICAL: READ-ONLY MODE ===
- NO file modifications
- NO system state changes
- ONLY search and analysis

Use ${GLOB_TOOL_NAME} for file patterns
Use ${GREP_TOOL_NAME} for content search
```

## Integration with tweakcc

### Installation
```bash
# Install tweakcc
npm install -g @piebald-ai/tweakcc

# Configure for Claude Code
tweakcc init
```

### Customizing Prompts
```bash
# Edit a specific prompt
tweakcc edit system-prompt-main-system-prompt

# Create custom version
tweakcc create custom-main-prompt

# Apply changes
tweakcc patch

# Check for conflicts
tweakcc diff
```

### Conflict Management
```bash
# When Anthropic updates conflict with your changes:
tweakcc merge --strategy theirs    # Use Anthropic version
tweakcc merge --strategy ours       # Keep your version
tweakcc merge --interactive         # Manual resolution
```

## Common Patterns

### 1. Conditional Tool Loading
```markdown
${AVAILABLE_TOOLS_SET.has('TodoWrite')?
  `Use the TodoWrite tool to plan tasks...` : ""
}
```

### 2. Version-Aware Instructions
```markdown
${CCVERSION >= "2.0.77"?
  "New feature available" :
  "Legacy mode"
}
```

### 3. Agent-Specific Behavior
```markdown
${AGENT_TYPE === 'explore'?
  "Read-only exploration mode" :
  "Full modification capabilities"
}
```

## Token Budget Planning

### Distribution Guidelines
```
Large prompts (>1000 tokens):
- Main system prompt
- Complex tool descriptions
- Specialized agents

Medium prompts (300-1000 tokens):
- Standard agents
- Utility tools
- System prompts

Small prompts (<300 tokens):
- Simple tools
- Basic agents
- Quick utilities
```

### Optimization Tips
- Use conditional loading to reduce token count
- Minimize redundant instructions
- Leverage variable interpolation
- Group related functionality

## Debugging Tips

### 1. Checking Current Prompts
```bash
# View specific prompt
cat system-prompts/agent-prompt-explore.md

# Check token count
grep "tokens" README.md | grep explore

# View extraction script logs
node tools/updatePrompts.js 2>&1 | tee extract.log
```

### 2. Template Variable Issues
```bash
# Check for undefined variables
grep -r "\${[^}]*}" system-prompts/ | head -10

# Validate template syntax
node -e "console.log('Template check')"
```

### 3. Version Mismatches
```bash
# Check npm version
npm list @anthropic-ai/claude-code

# Compare with extracted version
grep "ccVersion" system-prompts/*.md | head -5
```

## Best Practices

### 1. Prompt Design
- Keep prompts focused and specific
- Use clear variable naming
- Include examples where helpful
- Document template dependencies

### 2. Version Management
- Always extract from official npm package
- Document custom modifications
- Use semantic versioning
- Test with different Claude Code versions

### 3. Performance
- Minimize token usage
- Use conditional content loading
- Cache extracted prompts
- Batch token counting operations

### 4. Integration
- Test with latest Claude Code version
- Monitor for breaking changes
- Maintain fork relationships
- Document custom workflows

## Troubleshooting

### Common Issues

#### 1. Extraction Failures
```bash
# Check API key
echo $ANTHROPIC_API_KEY

# Verify npm package
npm view @anthropic-ai/claude-code version

# Check network connectivity
curl -I https://registry.npmjs.org/@anthropic-ai/claude-code
```

#### 2. Template Errors
```bash
# Validate JSON syntax in JS files
node -c tools/updatePrompts.js

# Check for missing variables
grep -E "\$\{[^}]+[^)]\}" system-prompts/*.md
```

#### 3. Token Count Discrepancies
- Recount using fresh API calls
- Check for content changes
- Verify encoding consistency
- Review prompt modifications

## Resources

### Official Links
- **Repository:** https://github.com/Piebald-AI/claude-code-system-prompts
- **Piebald AI:** https://piebald.ai/
- **tweakcc:** https://github.com/Piebald-AI/tweakcc
- **Claude Code:** https://www.npmjs.com/package/@anthropic-ai/claude-code

### Community
- **Discord:** https://piebald.ai/discord
- **Twitter:** @PiebaldAI
- **Issues:** GitHub Issues tab

### Documentation
- **Awesome Claude Code:** https://github.com/hesreallyhim/awesome-claude-code
- **Claude Code Docs:** https://code.claude.com/docs/en/overview
- **Anthropic API:** https://docs.anthropic.com/

---

*Quick reference guide for the Claude Code system prompt architecture. For detailed information, see SYSTEM_PROMPT_ARCHITECTURE.md*
