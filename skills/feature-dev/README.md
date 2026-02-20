# Feature Development Skill

A comprehensive, structured workflow for feature development with specialized agents for codebase exploration, architecture design, implementation, quality review, testing, and documentation.

## Overview

The Feature Development skill provides a systematic 9-phase approach to building new features. Instead of jumping straight into code, it guides you through understanding the codebase, asking clarifying questions, designing architecture, implementing, testing, and ensuring quality—resulting in better-designed features that integrate seamlessly with your existing code.

## Philosophy

Building features requires more than just writing code. You need to:
- **Understand the codebase** before making changes
- **Ask questions** to clarify ambiguous requirements
- **Design thoughtfully** before implementing
- **Test thoroughly** after building
- **Document properly** for future maintenance

This skill embeds these practices into a structured workflow.

## Installation

The skill is installed in `~/.claude/skills/feature-dev/`.

To verify installation:
```bash
ls ~/.claude/skills/feature-dev/
```

## Usage

### Command: `/feature-dev`

Launches a guided feature development workflow with 9 distinct phases.

```bash
/feature-dev Add user authentication with OAuth
```

Or simply:
```bash
/feature-dev
```

The command will guide you through the entire process interactively.

## The 9-Phase Workflow

| Phase | Name | Goal |
|-------|------|------|
| 1 | Discovery | Understand what needs to be built |
| 2 | Codebase Exploration | Understand relevant existing code and patterns |
| 3 | Clarifying Questions | Fill in gaps and resolve all ambiguities |
| 4 | Architecture Design | Design multiple implementation approaches |
| 5 | Implementation | Build the feature |
| 6 | Quality Review | Ensure code quality and correctness |
| 7 | Testing & Verification | Verify with tests |
| 8 | Documentation | Document what was built |
| 9 | Summary | Summarize accomplishments |

### Key Decision Points

The workflow pauses for your input at critical points:
- After Phase 1: Confirm feature understanding
- After Phase 3: Get answers to clarifying questions
- After Phase 4: Choose architecture approach
- Before Phase 5: Approve implementation start
- After Phase 6: Decide on issue fixes

## Specialized Agents

### code-explorer

Deeply analyzes existing codebase features by tracing execution paths, mapping architecture layers, and understanding patterns.

**Triggers when**: User asks to explore, trace, understand, or analyze code

**Use cases**:
- Understanding how existing features work
- Finding patterns before implementing new features
- Debugging by tracing code flow

### code-architect

Designs feature architectures by analyzing existing patterns and providing comprehensive implementation blueprints.

**Triggers when**: User asks to design, architect, or plan implementation

**Use cases**:
- Planning new feature structure
- Evaluating trade-offs between approaches
- Creating implementation blueprints

### code-reviewer

Reviews code for bugs, quality issues, and adherence to project conventions with confidence-based filtering.

**Triggers when**: User asks to review, check, or validate code

**Use cases**:
- Post-implementation review
- Pre-commit validation
- Quality assurance

## Sub-Skills

### codebase-exploration
Systematic approach to understanding existing codebases before making changes.

### architecture-design
Systematic approach to designing feature architectures with trade-off analysis.

### implementation-guide
Best practices for implementing features with clean, maintainable code.

### code-quality
Code review guidelines and quality standards.

### testing-strategy
Comprehensive testing strategy for ensuring code correctness.

## Utility Scripts

### init_feature.py

Initialize a feature development session:
```bash
python scripts/init_feature.py "Add user authentication"
python scripts/init_feature.py "Add caching" --format markdown
```

### validate_feature.py

Run validation checks on implementation:
```bash
python scripts/validate_feature.py --all
python scripts/validate_feature.py --check-types
python scripts/validate_feature.py --run-tests
```

### generate_summary.py

Generate summary of changes:
```bash
python scripts/generate_summary.py
python scripts/generate_summary.py --format markdown
python scripts/generate_summary.py --format commit
```

## Directory Structure

```
feature-dev/
├── SKILL.md                     # Main skill definition
├── README.md                    # This file
├── agents/
│   ├── code-explorer.md         # Codebase exploration agent
│   ├── code-architect.md        # Architecture design agent
│   └── code-reviewer.md         # Code review agent
├── commands/
│   └── feature-dev.md           # Main workflow command
├── scripts/
│   ├── init_feature.py          # Initialize feature session
│   ├── validate_feature.py      # Run validation checks
│   └── generate_summary.py      # Generate change summary
└── skills/
    ├── codebase-exploration/
    │   ├── SKILL.md
    │   └── references/
    │       ├── exploration-patterns.md
    │       └── file-tracing-guide.md
    ├── architecture-design/
    │   ├── SKILL.md
    │   └── references/
    │       ├── design-patterns.md
    │       └── trade-off-analysis.md
    ├── implementation-guide/
    │   ├── SKILL.md
    │   └── references/
    │       └── coding-best-practices.md
    ├── code-quality/
    │   ├── SKILL.md
    │   └── references/
    │       ├── review-checklist.md
    │       └── common-issues.md
    └── testing-strategy/
        ├── SKILL.md
        └── references/
            └── test-patterns.md
```

## When to Use This Skill

**Use for:**
- New features that touch multiple files
- Features requiring architectural decisions
- Complex integrations with existing code
- Features where requirements are somewhat unclear

**Don't use for:**
- Single-line bug fixes
- Trivial changes
- Well-defined, simple tasks
- Urgent hotfixes

## Best Practices

1. **Use the full workflow for complex features**: The 9 phases ensure thorough planning
2. **Answer clarifying questions thoughtfully**: Phase 3 prevents future confusion
3. **Choose architecture deliberately**: Phase 4 gives you options for a reason
4. **Don't skip testing**: Phase 7 catches issues before production
5. **Read the suggested files**: Agents identify key files—read them to understand context
6. **Document as you go**: Phase 8 ensures maintainability

## Troubleshooting

### Agents take too long

**Issue**: Code exploration or architecture agents are slow

**Solution**:
- This is normal for large codebases
- Agents run in parallel when possible
- The thoroughness pays off in better understanding

### Too many clarifying questions

**Issue**: Phase 3 asks too many questions

**Solution**:
- Be more specific in your initial feature request
- Provide context about constraints upfront
- Say "whatever you think is best" if truly no preference

### Architecture options overwhelming

**Issue**: Too many architecture options in Phase 4

**Solution**:
- Trust the recommendation—it's based on codebase analysis
- If still unsure, ask for more explanation
- Pick the pragmatic option when in doubt

## Version

1.0.0

## Credits

Based on the original feature-dev plugin by Anthropic, enhanced with:
- 5 specialized sub-skills with references
- 3 utility scripts for automation
- Extended 9-phase workflow (added Testing & Documentation)
- Strengthened agent prompts with detailed guidance
- Progressive disclosure design pattern
