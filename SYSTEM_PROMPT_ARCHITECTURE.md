# Claude Code System Prompt Architecture

*Comprehensive Documentation of Claude Code's Multi-Prompt System*

## Overview

Claude Code doesn't use a single monolithic system prompt. Instead, it employs a sophisticated **multi-prompt architecture** consisting of 65+ specialized system prompts that work together to provide the complete Claude Code experience. This architecture allows for:

- **Conditional prompt assembly** based on environment and configuration
- **Specialized sub-agents** with focused capabilities
- **Modular tool descriptions** for each builtin tool
- **Dynamic context-aware behavior** through prompt interpolation

## Architecture Components

### 1. Core System Prompt (2,852 tokens)
**File:** `system-prompt-main-system-prompt.md`

The main system prompt defines Claude Code's fundamental behavior, including:
- Output style configuration
- Security policies for ethical AI use
- Tool usage policies and best practices
- Planning methodology without timelines
- Professional objectivity standards
- Task management principles

**Key Features:**
- Uses template variables for dynamic content injection
- Conditional sections based on available tools
- Template syntax: `${VARIABLE_NAME}` and `{{VARIABLE_NAME}}`

### 2. Tool Descriptions (19 files, ~8,000+ total tokens)

Each builtin tool has its own dedicated system prompt explaining its purpose, usage, and parameters.

#### Core File Operations Tools
- **`tool-description-readfile.md`** (439 tokens) - Reading individual files with line ranges
- **`tool-description-edit.md`** (278 tokens) - Exact string replacements in files
- **`tool-description-write.md`** (159 tokens) - Creating/overwriting files
- **`tool-description-glob.md`** (122 tokens) - File pattern matching
- **`tool-description-grep.md`** (300 tokens) - Content search with regex

#### Advanced Tools
- **`tool-description-task.md`** (1,210 tokens) - Launching specialized sub-agents
- **`tool-description-todowrite.md`** (2,167 tokens) - Task list management
- **`tool-description-enterplanmode.md`** (970 tokens) - Plan mode entry
- **`tool-description-exitplanmode-v2.md`** (447 tokens) - Plan approval workflow
- **`tool-description-skill.md`** (444 tokens) - Executing skills in conversation

#### System Integration Tools
- **`tool-description-bash.md`** (1,086 tokens) - Shell command execution
- **`tool-description-askuserquestion.md`** (194 tokens) - User interaction
- **`tool-description-webfetch.md`** (265 tokens) - Web content retrieval
- **`tool-description-websearch.md`** (334 tokens) - Web search functionality
- **`tool-description-mcpsearch.md`** (477 tokens) - MCP tool discovery

#### Specialized Tools
- **`tool-description-computer.md`** (161 tokens) - Chrome browser automation
- **`tool-description-notebookedit.md`** (121 tokens) - Jupyter notebook editing
- **`tool-description-lsp.md`** (255 tokens) - Language Server Protocol

### 3. Agent Prompts (27 files, ~15,000+ total tokens)

Specialized prompts for sub-agents and AI-powered utilities.

#### Core Sub-Agents
- **`agent-prompt-explore.md`** (516 tokens) - File search and codebase exploration specialist
  - **Key Features:** Read-only mode, efficient parallel searches, absolute path returns
  - **Strengths:** Glob patterns, regex content search, file analysis
  - **Restrictions:** No file modifications, no system state changes

- **`agent-prompt-plan-mode-enhanced.md`** (633 tokens) - Enhanced planning agent
  - **Key Features:** Multi-phase planning workflow, user approval integration
  - **Capabilities:** Architecture design, implementation planning, critical file identification

- **`agent-prompt-task-tool.md`** (294 tokens) - Task execution agent
- **`agent-prompt-task-tool-extra-notes.md`** (129 tokens) - Additional task tool guidelines

#### Creation Assistants
- **`agent-prompt-agent-creation-architect.md`** (1,110 tokens) - Custom agent creation specialist
  - **Purpose:** Design and specify custom AI agents with detailed specifications
  - **Output:** Complete agent implementation plans

- **`agent-prompt-claudemd-creation.md`** (384 tokens) - CLAUDE.md documentation generator
  - **Function:** Analyze codebases and generate comprehensive documentation files

- **`agent-prompt-status-line-setup.md`** (1,350 tokens) - Status line configuration agent

#### Slash Commands (Skills)
- **`agent-prompt-security-review-slash.md`** (2,610 tokens) - Comprehensive security analysis
  - **Focus:** Vulnerability detection, OWASP compliance, exploit analysis
  - **Scope:** Code changes, security patterns, defensive recommendations

- **`agent-prompt-pr-comments-slash-command.md`** (402 tokens) - GitHub PR interaction
- **`agent-prompt-review-pr-slash-command.md`** (243 tokens) - Pull request code review

#### Utility Agents
- **`agent-prompt-conversation-summarization.md`** (1,121 tokens) - Conversation compaction
- **`agent-prompt-session-title-and-branch-generation.md`** (333 tokens) - Session organization
- **`agent-prompt-session-search-assistant.md`** (444 tokens) - Session discovery
- **`agent-prompt-claude-guide-agent.md`** (763 tokens) - Claude Code help and guidance

#### Analysis Utilities
- **`agent-prompt-bash-command-prefix-detection.md`** (835 tokens) - Security analysis
- **`agent-prompt-bash-output-summarization.md`** (605 tokens) - Output processing
- **`agent-prompt-command-file-path-extraction.md`** (286 tokens) - Path extraction
- **`agent-prompt-user-sentiment-analysis.md`** (205 tokens) - User experience monitoring

### 4. System Prompts (8 files, ~5,000+ tokens)

Specialized system prompts for specific contexts and modes.

- **`system-prompt-learning-mode.md`** (1,042 tokens) - Educational mode with human collaboration
- **`system-prompt-claude-in-chrome-browser-automation.md`** (758 tokens) - Browser automation
- **`system-prompt-mcp-cli.md`** (1,335 tokens) - Model Context Protocol integration
- **`system-prompt-censoring-assistance-with-malicious-activities.md`** (98 tokens) - Ethical guidelines
- **`system-prompt-git-status.md`** (95 tokens) - Git status display
- **`system-prompt-scratchpad-directory.md`** (172 tokens) - Temporary file management

### 5. System Reminders (3 files, ~1,900+ tokens)

Dynamic reminders for specific operational modes.

- **`system-reminder-plan-mode-is-active.md`** (1,330 tokens) - Enhanced plan mode with parallel exploration
- **`system-reminder-plan-mode-is-active-for-subagents.md`** (310 tokens) - Simplified plan mode for sub-agents
- **`system-reminder-plan-mode-re-entry.md`** (236 tokens) - Plan mode state management

## Template System

### Variable Interpolation
System prompts use a sophisticated templating system with two syntaxes:

1. **Conditional Variables:** `${VARIABLE_NAME!==null?'value if true':'value if false'}`
2. **Simple Variables:** `${VARIABLE_NAME}` or `{{VARIABLE_NAME}}`

### Common Variables
- `OUTPUT_STYLE_CONFIG` - User-configured output style
- `SECURITY_POLICY` - Ethical AI usage guidelines
- `AVAILABLE_TOOLS_SET` - Currently enabled tools
- `AGENT_TYPE_REGISTRY_STRING` - Available sub-agent types
- `TASK_TOOL_NAME`, `BASH_TOOL_NAME`, etc. - Tool name references

### Example from Main System Prompt
```markdown
${OUTPUT_STYLE_CONFIG!==null?'according to your "Output Style" below, which describes how you should respond to user queries.':"with software engineering tasks."} Use the instructions below and the tools available to you to assist the user.
```

## Extraction and Update Process

### Automated Extraction Script
**File:** `tools/updatePrompts.js`

The system prompts are extracted using a Node.js script that:

1. **Downloads** the latest Claude Code npm package
2. **Extracts** prompts from the compiled JavaScript using string matching
3. **Counts tokens** using Anthropic's API for each prompt
4. **Generates** markdown files with metadata headers
5. **Updates** the README.md with current token counts
6. **Maintains** changelog with version history

### Token Counting
- Uses Anthropic's official token counting API
- Batched processing with rate limiting (5 requests per batch, 100ms delay)
- Results stored in markdown headers: `(**X** tks)`

### Changelog Tracking
**File:** `CHANGELOG.md`
- Tracks changes across 60+ versions since v2.0.14
- Categorizes changes: NEW, REMOVED, updated content
- Records token deltas for each version
- Includes release dates from npm registry

## Architecture Benefits

### 1. Modularity
- Each component can be updated independently
- Conditional loading reduces unnecessary context
- Specialized prompts for specific use cases

### 2. Maintainability
- Clear separation of concerns
- Version tracking with detailed changelog
- Automated extraction prevents manual errors

### 3. Flexibility
- Dynamic variable interpolation
- Context-aware prompt assembly
- Environment-specific behavior

### 4. Performance
- Smaller prompt sizes for specific tasks
- Parallel execution capabilities
- Efficient token usage

## Integration with Piebald

This repository is maintained by **Piebald AI** and integrates with their tools:

### tweakcc (System Prompt Customization)
- **Purpose:** Customize individual prompt pieces as markdown files
- **Function:** Patches npm-based or binary Claude Code installations
- **Features:** Diffing, conflict management, version control

### Piebald Platform
- **URL:** https://piebald.ai/
- **Purpose:** Ultimate agentic AI developer experience
- **Integration:** Uses these prompts for enhanced development workflows

## Usage Statistics

**Total Files:** 65+ system prompts
**Total Content:** ~40,000+ tokens across all prompts
**Categories:**
- 27 Agent Prompts (~15,000 tokens)
- 19 Tool Descriptions (~8,000 tokens)
- 8 System Prompts (~5,000 tokens)
- 3 System Reminders (~1,900 tokens)
- Additional utility prompts

## Version History

**Current Version:** Claude Code v2.1.1 (January 7th, 2026)
**Repository Updates:** Within minutes of each Claude Code release
**Tracking:** 60+ versions documented in CHANGELOG.md

## Future Enhancements

The Piebald team is developing:
- System reminder creator/editor in tweakcc
- Enhanced prompt customization tools
- Advanced prompt versioning and diffing
- Community-driven prompt sharing

## License

MIT License - Piebald LLC (2025)

---

*This documentation is automatically generated from the extracted system prompts in the claude-code-system-prompts repository. For the most up-to-date information, visit https://github.com/Piebald-AI/claude-code-system-prompts*
