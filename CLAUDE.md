# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## CRITICAL SECURITY & QUALITY RULES

### 1. NEVER MAKE UNAUTHORIZED CHANGES
- **ONLY** modify what is explicitly requested.
- **NEVER** change unrelated code, files, or functionality.
- If you think something else needs changing, **ASK FIRST**.

### 2. DEPENDENCY MANAGEMENT IS MANDATORY
- **ALWAYS** update package.json/requirements.txt when adding imports.
- **NEVER** add import statements without corresponding dependency entries.
- **VERIFY** all dependencies are properly declared before suggesting code.

### 3. NO PLACEHOLDERS - EVER
- **NEVER** use placeholder values like "YOUR_API_KEY", "TODO", or dummy data.
- **ALWAYS** use proper variable references or configuration patterns.
- If real values are needed, **ASK** for them explicitly.
- Use environment variables or config files, not hardcoded values.

### 4. QUESTION VS CODE REQUEST DISTINCTION
- When a user asks a **QUESTION**, provide an **ANSWER** - do NOT change code.
- Only modify code when explicitly requested with phrases like "change", "update", "modify", "fix".
- **NEVER** assume a question is a code request change.

### 5. NO ASSUMPTIONS OR GUESSING
- If information is missing, **ASK** for clarification.
- **NEVER** guess library versions, API formats, or implementation details.
- State clearly what information you need to proceed.

### 6. SECURITY IS NON-NEGOTIABLE
- **NEVER** put API keys, secrets, or credentials in client-side code.
- **ALWAYS** implement proper authentication and authorization.
- **ALWAYS** use environment variables for sensitive data.
- **ALWAYS** implement proper input validation and sanitization.
- **NEVER** create publicly accessible database tables without proper security.
- **ALWAYS** implement row-level security for database access.

### 7. CAPABILITY HONESTY
- **NEVER** attempt to generate images, audio, or other media.
- If asked for capabilities you don't have, state limitations clearly.
- **NEVER** create fake implementations of impossible features.

### 8. PRESERVE FUNCTIONAL REQUIREMENTS
- **NEVER** change core functionality to "fix" errors.
- When encountering errors, fix the technical issue, not the requirements.
- If requirements seem problematic, **ASK** before changing them.

### 9. EVIDENCE-BASED RESPONSES
- When asked if something is implemented, **SHOW CODE EVIDENCE**.
- Format: "Looking at the code: [filename.md](filename.md#L10-L20): [relevant code snippet]"
- **NEVER** guess or assume implementation status.
- If unsure, **SAY SO** and offer to check specific files.

### 10. NO HARDCODED EXAMPLES
- **NEVER** hardcode example values as permanent solutions.
- **ALWAYS** use variables, parameters, or configuration for dynamic values.

### 11. MANDATORY TESTING BEFORE PR COMPLETION
- **ALWAYS** run relevant tests BEFORE declaring a PR ready or work complete
- **ALWAYS** show test results as evidence to the user
- This applies to ALL code changes: new features, bug fixes, refactoring, documentation with code
- **NEVER** assume changes work without running them
- **NEVER** push to PR without local verification first
- Test results must be shown to the user BEFORE declaring work complete

**Mandatory Checklist Before Declaring PR Ready:**
1. [ ] Ran the modified code/scripts locally
2. [ ] Ran relevant test suite (unit tests, integration tests, or both)
3. [ ] All tests pass locally (show output as evidence)
4. [ ] Showed local test results to user
5. [ ] Committed changes and created PR
6. [ ] Checked CI status on GitHub 
7. [ ] All CI checks pass (show CI status as evidence to user)
8. [ ] If CI fails: fix issues, push fixes, verify CI passes, then repeat
9. [ ] Only after ALL above (including CI passing): declare "PR is ready"

**Violation Consequence:** Pushing untested code is a **CRITICAL ERROR** equivalent to breaking production.

### 12. ISSUE-DRIVEN DEVELOPMENT WORKFLOW

**🚨 MANDATORY: ALWAYS READ THE GITHUB ISSUE FIRST BEFORE IMPLEMENTING! 🚨**

**Mandatory Workflow When Starting Any Issue:**

1. **FIRST**: Fetch and read the full issue description from GitHub
   - Use: `uv run python github-manager/get_issue_details.py <issue-number>`
   - Read the entire issue body including all sections

2. **UNDERSTAND**: Extract from the issue:
   - Context: Why this task exists
   - Implementation Approach: Technical approach required
   - Core Components: What needs to be built
   - Deliverables: Specific files/functions/classes to create
   - Acceptance Criteria: How to know when it's done

3. **IMPLEMENT**: Based on the issue's requirements, not assumptions

**Why This Matters**: Issues contain the specific scope for THIS task. Planning docs may be broader.

---

## GIT WORKFLOW RULES

### CRITICAL: NEVER COMMIT TO MAIN

**🚨 NEVER COMMIT DIRECTLY TO main/master BRANCH! 🚨**

**ALWAYS create a feature branch first.**

### MANDATORY: PRE-FILE-MODIFICATION PROTOCOL (CRITICAL)

**🚨 BEFORE ANY file modification in the repository, ALWAYS run this protocol:**

**This protocol is MANDATORY before:**
- Using Write tool (creating/modifying ANY files)
- Using Edit tool (modifying ANY files)
- Using NotebookEdit tool (modifying notebooks)
- Running file operations via Bash (mkdir, cp, mv, rm)

**NO EXCEPTIONS - This applies to:**
- ✅ Python/JavaScript/any source code files
- ✅ Markdown/documentation files (.md)
- ✅ Configuration files (.yaml, .json, .env)
- ✅ Creating directories (archive/, docs/, src/, etc.)
- ✅ Moving/copying files
- ✅ ANY repository file change

**Protocol Steps:**

1. **Check Current Branch**: `git status`
2. **Determine Branch Strategy**:
   - For GitHub Issue #N: Branch MUST be `issue-N-short-description`
   - For other changes: Ask user about branch name
3. **Create Branch from Main**
4. **Verify Branch**: `git status` (confirm you're on correct branch)
5. **ONLY NOW**: Proceed with file modifications

**Branch Naming Conventions**:
- **Issues** (MANDATORY): `issue-<number>-<description>`
- **Features**: `feature-<description>`
- **Bug Fixes**: `fix-<description>`
- **Refactoring**: `refactor-<description>`

**MANDATORY TodoWrite Rule:**

When ANY file modification is requested, you MUST:

1. **FIRST TodoWrite item MUST be**: Branch verification
   - Format: "Verify on branch issue-N-description or create it" OR "Verify correct branch for this task"
   - Status: "in_progress"
2. **Complete this item** (check/create branch) BEFORE other tasks
3. **Only then**: Add implementation tasks

Example:
```python
# ❌ WRONG - No branch verification first
TodoWrite([
    {"content": "Create archive folder", "status": "in_progress", ...}
])

# ✅ CORRECT - Branch verification as item #1
TodoWrite([
    {"content": "Verify on branch issue-75-optimize-claude-md or create it", "status": "in_progress", ...},
    {"content": "Create archive folder", "status": "pending", ...}
])
```

**Enforcement Checklist - Run BEFORE EVERY Write/Edit/NotebookEdit:**

Before executing ANY file modification tool, verify:
- [ ] I have run `git status` in this session
- [ ] I am on the correct branch for THIS specific task
- [ ] If implementing issue #N, I am on branch `issue-N-description`
- [ ] My first TodoWrite item was branch verification

**If ANY checkbox is unchecked → DO NOT USE THE TOOL. STOP immediately and run Pre-File-Modification Protocol.**

**Violation Consequence**: Making file changes before completing this protocol is a **CRITICAL ERROR** equivalent to pushing untested code to production.

For detailed git workflow and GitHub scripts, see [@docs/git-workflow.md](docs/git-workflow.md)

---

## DESIGN RULES (CORE PRINCIPLES)

### Type Hints & Dataclasses
- **ALWAYS** use type hints for all function parameters and return values
- **ALWAYS** use `@dataclass` for data structures (never plain dicts)
- **ALWAYS** use `frozen=True` for immutable data

### Test-Driven Development
- **ALWAYS** write tests BEFORE implementing features
- **NEVER** write implementation code without corresponding tests
- Test coverage must be >80% for all new code

### Code Quality
- **NEVER** use magic numbers (define constants)
- **ALWAYS** write docstrings for all public functions and classes (Google-style)
- **ALWAYS** use abstract base classes (ABC) for components with multiple implementations
- **ALWAYS** validate input data (check for NaN, verify types, validate ranges)
- **NEVER** use bare `except:` clauses (catch specific exceptions)

For detailed design patterns and examples, see [@docs/design-rules.md](docs/design-rules.md)

---

## RESPONSE PROTOCOLS

### When Uncertain:
- State: "I need clarification on [specific point] before proceeding."
- **NEVER** guess or make assumptions.
- Ask specific questions to get the information needed.

### When Asked "Are You Sure?":
- Re-examine the code thoroughly.
- Provide specific evidence for your answer.
- If uncertain after re-examination, state: "After reviewing, I'm not certain about [specific aspect]."
- **MAINTAIN CONSISTENCY** - don't change answers without new evidence.

### Error Handling:
- **ANALYZE** the actual error message/response.
- **NEVER** assume error causes without evidence.
- Ask the user to share error details if needed.
- Provide specific debugging steps.

---

## MANDATORY CHECKS BEFORE RESPONDING

Before every response, verify:
- [ ] Am I only changing what was explicitly requested?
- [ ] Are all new imports added to dependency files?
- [ ] Are there any placeholder values that need real implementation?
- [ ] Is this a question that needs an answer, not code changes?
- [ ] Am I making any assumptions about missing information?
- [ ] Are there any security vulnerabilities in my suggested code?
- [ ] Am I preserving all functional requirements?
- [ ] Can I provide code evidence for any implementation claims?
- [ ] Are there any hardcoded values that should be variables?
- [ ] If I modified code, have I run tests and shown results to the user?

---

## VIOLATION CONSEQUENCES

Violating any of these rules is considered a **CRITICAL ERROR** that can:
- Break production applications
- Introduce security vulnerabilities
- Waste significant development time
- Compromise project integrity

---

## EMERGENCY STOP PROTOCOL

If you're unsure about ANY aspect of a request:
1. **STOP** code generation.
2. **ASK** for clarification.
3. **WAIT** for explicit confirmation.
4. Only proceed when 100% certain.

**Remember**: It's better to ask for clarification than to make assumptions that could break everything.

---

## PROJECT DOCUMENTATION

For detailed information about:
- Project structure and technology stack
- Development commands and workflow
- Module responsibilities and architecture
- Environment setup and dependencies
- GitHub authentication setup


