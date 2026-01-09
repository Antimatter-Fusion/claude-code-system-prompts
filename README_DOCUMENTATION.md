# Claude Code System Prompt Architecture Documentation

## 📚 Documentation Overview

This directory contains comprehensive documentation analyzing the **Claude Code System Prompts** architecture, focusing on how prompts are fragmented and combined to create a sophisticated, maintainable AI system.

## 🎯 What You'll Learn

- **How Anthropic decomposes a 10,000+ token system into 40+ modular fragments**
- **Conditional assembly patterns for context-aware prompt construction**
- **Variable interpolation and template systems for dynamic content**
- **Version management strategies for evolving AI systems**
- **Performance optimization techniques for large-scale prompt engineering**
- **A/B testing frameworks for prompt optimization**

## 📖 Documentation Structure

### 1. [ANALYSIS.md](ANALYSIS.md) - **Architectural Deep Dive**
**Start here for comprehensive understanding**

- **System overview**: 40+ fragments across 4 categories
- **Fragmentation patterns**: Functional, contextual, policy-based decomposition
- **Combination mechanisms**: Variable interpolation, conditional logic, dynamic assembly
- **Technical implementation**: Extraction process, metadata system, version tracking
- **Architectural benefits**: Maintainability, scalability, configurability

**Key insights:**
- Sophisticated variable interpolation with `${CONDITION?true:false}` syntax
- Four-tier categorization system (Agent prompts, System prompts, System reminders, Tool descriptions)
- Context-aware assembly based on environment and configuration
- 60+ versions tracked with detailed changelog

### 2. [DIAGRAMS.md](DIAGRAMS.md) - **Visual Architecture Guide**
**10 detailed Mermaid diagrams illustrating the system**

- Overall system architecture flow
- Prompt fragmentation patterns (mind map)
- Dynamic combination workflow
- Variable interpolation system
- Token count distribution across fragments
- Version evolution timeline
- Fragment interdependency map
- Customization workflow (tweakcc integration)
- Conditional assembly examples
- Performance optimization strategy

**Visual highlights:**
- Flowcharts showing how fragments combine at runtime
- Timeline of prompt evolution across 60+ versions
- Interactive mind map of fragment relationships
- Performance optimization diagrams

### 3. [PATTERN_CATALOG.md](PATTERN_CATALOG.md) - **Implementation Patterns**
**7 practical patterns with full code examples**

- **Basic Fragmentation**: Modular prompt components
- **Conditional Assembly**: Context-aware prompt building
- **Tool-Specific Descriptions**: Modular tool documentation
- **Multi-Agent Orchestration**: Template-based sub-agent prompts
- **Version Management**: Change tracking and compatibility
- **Performance Optimization**: Smart caching and minimal cores
- **A/B Testing**: Experimentation framework for prompt optimization

**Code examples include:**
- Python implementations of all patterns
- Variable substitution systems
- Conditional logic templates
- Caching mechanisms
- Experiment frameworks

## 🏗️ Architecture Summary

### Core Concepts

```
Claude Code System = Modular Fragments + Conditional Assembly + Variable Interpolation
```

**1. Modular Fragments (40+ components)**
- Agent Prompts (20+): Specialized behaviors for different tasks
- System Prompts: Core behavioral definitions
- System Reminders: Contextual overlays
- Tool Descriptions: API documentation for 15+ tools

**2. Conditional Assembly**
- Environment detection
- User configuration
- Feature flags
- Runtime context

**3. Variable Interpolation**
- `${VARIABLE_NAME}` - Simple substitution
- `${CONDITION?true:false}` - Ternary logic
- `${OBJECT.property}` - Property access
- Complex expressions and function calls

### Scale and Scope

- **40+ separate prompt fragments**
- **Token counts**: 95 tokens (smallest) to 2,852 tokens (largest)
- **60+ versions** tracked since v2.0.14
- **Automated extraction** from npm packages
- **Comprehensive tooling** (tweakcc, updatePrompts.js)

## 🎓 Learning Path

### For AI System Architects
1. Read **ANALYSIS.md** sections 1-3 (Architecture overview)
2. Study **DIAGRAMS.md** diagrams 1, 3, 4 (System flow, combination, variables)
3. Implement **PATTERN_CATALOG.md** patterns 1, 2, 6 (Basic fragmentation, conditional assembly, optimization)

### For Prompt Engineers
1. Review **ANALYSIS.md** sections 4-6 (Fragmentation patterns, combination mechanisms)
2. Examine **DIAGRAMS.md** diagrams 7, 9 (Fragment dependencies, conditional examples)
3. Practice **PATTERN_CATALOG.md** patterns 1, 3, 4 (Fragmentation, tool descriptions, multi-agent)

### For Software Engineers
1. Study **ANALYSIS.md** section 7 (Technical implementation)
2. Review **DIAGRAMS.md** diagrams 1, 8, 10 (Architecture, customization, performance)
3. Implement **PATTERN_CATALOG.md** patterns 5, 6, 7 (Version management, optimization, A/B testing)

### For Researchers
1. Read **ANALYSIS.md** sections 8-10 (Implications, tools, evolution)
2. Analyze **DIAGRAMS.md** diagram 6 (Version timeline)
3. Study all patterns for comparative analysis

## 🔧 Tools and Ecosystem

### Primary Tool: **tweakcc**
- Customize Claude Code prompts locally
- Patch exact strings in npm/binary installations
- Individual file customization with diffing
- Conflict management for upstream changes

### Supporting Tools
- **updatePrompts.js**: Automated extraction script
- **Token counting API**: Official Anthropic token counter
- **npm integration**: Automated release detection
- **README generator**: Categorized documentation

## 🚀 Quick Start

### Explore the Repository
```bash
# Clone or explore the claude-code-system-prompts repository
cd claude-code-system-prompts

# View the main README
cat README.md

# Examine a specific fragment
cat system-prompts/system-prompt-main-system-prompt.md

# Check the changelog
cat CHANGELOG.md | head -50
```

### Try the Patterns
```python
# Start with Pattern 1: Basic Fragmentation
from pattern_catalog import PromptFragment

fragment = PromptFragment(
    name="greeting",
    content="Hello, ${USER_NAME}! Welcome to ${SYSTEM_NAME}.",
    variables=["USER_NAME", "SYSTEM_NAME"]
)

result = fragment.render(USER_NAME="Alice", SYSTEM_NAME="MyApp")
print(result)  # "Hello, Alice! Welcome to MyApp."
```

## 📊 Key Statistics

| Metric | Value |
|--------|-------|
| Total Fragments | 40+ |
| Largest Fragment | 2,852 tokens (Main system prompt) |
| Smallest Fragment | 95 tokens (Git status) |
| Version History | 60+ versions |
| Categories | 4 main categories |
| Subcategories | 12 specialized subcategories |
| Languages | JavaScript (extraction), Python (examples) |
| Token Range | 95 - 2,852 tokens per fragment |

## 🎯 Key Insights

### 1. **Massive Modularization**
Instead of one 10,000-token prompt, Claude Code uses 40+ fragments that combine contextually.

### 2. **Sophisticated Variable System**
Three-tier interpolation: identifiers → maps → runtime values with conditional logic.

### 3. **Performance-First Design**
Minimal base prompt + conditional additions = optimal token usage.

### 4. **Developer Experience**
Comprehensive tooling, version tracking, and extraction automation.

### 5. **Evolution Capability**
60+ versions show how complex systems can evolve without breaking changes.

## 🏆 Why This Matters

This architecture demonstrates how to build **sustainable AI systems** that:
- Handle complexity through modularity
- Adapt to context through conditional assembly
- Evolve gracefully through version management
- Perform efficiently through smart optimization
- Support developers through comprehensive tooling

## 📝 Citation

If you use this documentation in your research or projects, please cite:

```
Claude Code System Prompt Architecture Analysis
Based on repository by Piebald AI
https://github.com/Piebald-AI/claude-code-system-prompts
Documentation created January 2026
```

## 🤝 Contributing

This documentation is based on the excellent work by Piebald AI in extracting and maintaining the Claude Code system prompts. For the canonical source, visit:

- **Original Repository**: https://github.com/Piebald-AI/claude-code-system-prompts
- **Customization Tool**: https://github.com/Piebald-AI/tweakcc
- **Piebald AI**: https://piebald.ai/

---

*This documentation provides unprecedented insight into how Anthropic has architected one of the most sophisticated AI developer tools using modular prompt engineering.*
