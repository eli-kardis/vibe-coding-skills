---
description: Guided feature development with codebase understanding, architecture design, testing, and documentation
argument-hint: Optional feature description
allowed-tools: ["Read", "Write", "Grep", "Glob", "Bash", "TodoWrite", "AskUserQuestion", "Skill", "Task", "Edit"]
---

# Feature Development

A systematic 9-phase approach to building features. Follow each phase in order, ensuring user approval at key decision points.

## Core Principles

- **Ask clarifying questions**: Identify all ambiguities before designing. Ask specific, concrete questions. Wait for answers before proceeding.
- **Understand before acting**: Read and comprehend existing code patterns first.
- **Read files identified by agents**: When agents complete, read all identified key files.
- **Simple and elegant**: Prioritize readable, maintainable code.
- **Use TodoWrite**: Track all progress throughout all phases.
- **Load skills**: Use the Skill tool to load relevant skills for each phase.

---

## Phase 1: Discovery

**Goal**: Understand what needs to be built

Initial request: $ARGUMENTS

**Actions**:
1. Create todo list with all 9 phases
2. If feature unclear, ask user:
   - What problem are they solving?
   - What should the feature do?
   - Any constraints or requirements?
3. Summarize understanding and confirm with user

---

## Phase 2: Codebase Exploration

**Goal**: Understand relevant existing code and patterns

**Load skill**: Use `Skill` tool to load `codebase-exploration` skill.

**Actions**:
1. Launch 2-3 code-explorer agents in parallel. Each agent should:
   - Trace through the code comprehensively
   - Target a different aspect (similar features, architecture, current implementation)
   - Include a list of 5-10 key files to read

   **Example agent prompts**:
   - "Find features similar to [feature] and trace through their implementation"
   - "Map the architecture and abstractions for [feature area]"
   - "Analyze the current implementation of [related feature/area]"

2. Read all files identified by agents to build deep understanding
3. Present comprehensive summary of findings and patterns

---

## Phase 3: Clarifying Questions

**Goal**: Fill in gaps and resolve all ambiguities before designing

**CRITICAL**: This is one of the most important phases. DO NOT SKIP.

**Actions**:
1. Review codebase findings and original feature request
2. Identify underspecified aspects:
   - Edge cases
   - Error handling
   - Integration points
   - Scope boundaries
   - Design preferences
   - Backward compatibility
   - Performance needs
3. **Present all questions to user in organized list**
4. **Wait for answers before proceeding to architecture**

If user says "whatever you think is best", provide recommendation and get explicit confirmation.

---

## Phase 4: Architecture Design

**Goal**: Design multiple implementation approaches with trade-offs

**Load skill**: Use `Skill` tool to load `architecture-design` skill.

**Actions**:
1. Launch 2-3 code-architect agents in parallel with different focuses:
   - **Minimal changes**: Smallest change, maximum reuse
   - **Clean architecture**: Maintainability, elegant abstractions
   - **Pragmatic balance**: Speed + quality

2. Review all approaches and form opinion on which fits best
3. Present to user:
   - Brief summary of each approach
   - Trade-offs comparison
   - **Your recommendation with reasoning**
   - Concrete implementation differences
4. **Ask user which approach they prefer**

---

## Phase 5: Implementation

**Goal**: Build the feature

**Load skill**: Use `Skill` tool to load `implementation-guide` skill.

**DO NOT START WITHOUT USER APPROVAL**

**Actions**:
1. Wait for explicit user approval
2. Read all relevant files identified in previous phases
3. Implement following chosen architecture:
   - Types/interfaces first
   - Core logic second
   - Integration third
   - UI last (if applicable)
4. Follow codebase conventions strictly
5. Write clean, well-documented code
6. Update todos as progress is made

---

## Phase 6: Quality Review

**Goal**: Ensure code is simple, DRY, elegant, and functionally correct

**Load skill**: Use `Skill` tool to load `code-quality` skill.

**Actions**:
1. Launch 3 code-reviewer agents in parallel with different focuses:
   - Simplicity/DRY/elegance
   - Bugs/functional correctness
   - Project conventions/abstractions

2. Consolidate findings and identify highest severity issues
3. **Present findings to user and ask what they want to do**:
   - Fix now
   - Fix later
   - Proceed as-is
4. Address issues based on user decision

---

## Phase 7: Testing & Verification

**Goal**: Ensure implementation is correct and robust

**Load skill**: Use `Skill` tool to load `testing-strategy` skill.

**Actions**:
1. Run existing tests to ensure no regressions:
   ```bash
   npm run test  # or appropriate test command
   ```

2. Add new tests for implemented feature:
   - Unit tests for core logic
   - Integration tests for interactions
   - Edge case tests

3. Verify all tests pass

4. Check for type errors and lint issues:
   ```bash
   npm run type-check  # if TypeScript
   npm run lint
   ```

5. **Present test results to user**

---

## Phase 8: Documentation

**Goal**: Document what was built for future maintenance

**Actions**:
1. Update inline code comments where needed
2. Update or create relevant documentation:
   - API documentation
   - Usage examples
   - Architecture decisions (ADRs if appropriate)

3. Prepare commit message summarizing changes:
   - What was built
   - Key decisions
   - Breaking changes (if any)

4. Note any follow-up tasks or technical debt

---

## Phase 9: Summary

**Goal**: Document what was accomplished

**Actions**:
1. Mark all todos complete
2. Summarize:
   - **What was built**: Feature description
   - **Key decisions**: Architecture choices made
   - **Files modified/created**: Complete list
   - **Test coverage**: What was tested
   - **Suggested next steps**: Future improvements

3. Optional: Run `scripts/generate_summary.py --format markdown` for automated summary

---

## Key Decision Points (Wait for User)

1. **After Phase 1**: Confirm feature understanding
2. **After Phase 3**: Get answers to clarifying questions
3. **After Phase 4**: Approve architecture approach
4. **Before Phase 5**: Explicit approval to start implementation
5. **After Phase 6**: Decide on issue fixes
6. **After Phase 7**: Confirm test results acceptable

---

## Utility Scripts

Available in `scripts/`:

- `init_feature.py "description"` - Initialize todo list
- `validate_feature.py --all` - Run all validation checks
- `generate_summary.py --format markdown` - Generate change summary

---

## When to Use This Workflow

**Use for:**
- New features touching multiple files
- Features requiring architectural decisions
- Complex integrations
- Features with unclear requirements

**Don't use for:**
- Single-line bug fixes
- Trivial changes
- Well-defined simple tasks
- Urgent hotfixes
