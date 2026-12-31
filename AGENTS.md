# Development project

Implement the project specifications and technical architecture incrementally. The current priority is a reproducible development environment for IntelliJ IDEA. User stories and UX are still pending.

## Scope of work

- Read the current request and the relevant local copies of Google Drive documents in `docs/specs/`. Check the architecture, applicable requirements and recorded decisions before making changes.
- Treat copied documents as reference material. Keep remarks and decisions separate so a refreshed copy cannot overwrite them.
- Implement a feature only when explicitly instructed to implement a user story. Make fixes and changes only when explicitly requested. A new or updated specification alone never starts implementation.
- Keep changes within the requested scope. Do not invent stories, acceptance criteria, screen layouts, interactions or technical decisions.

## Document code

- Document all new and changed project code in English, including tests, templates and browser scripts. Assume readers know the languages, frameworks and database. Explain the purpose, domain rules, side effects and non-obvious decisions or edge cases. Skip explanations of routine syntax.
- Place a concise comment immediately above each function or method, before any decorators. List every user story that depends on its behavior, including stories that use it through shared code. Follow the existing format, for example `# US-501, US-502 — Recheck eligibility and capacity before saving an assignment.` Use the appropriate comment syntax for each file.
- For code outside functions, place the comment above the relevant class or block. Add inline comments where a particular step needs explanation. Cite applicable business rules or recorded decisions by ID when they explain the behavior.
- Verify story IDs against `docs/specs/05 User stories/` and check callers for dependencies. If no user story applies, explain the technical purpose without inventing a reference.
- Before delivery, check that comments and story lists still match the code. Update shared functions' references whenever a story starts or stops depending on them, even if their implementation stays the same.

## Test every acceptance criterion

- For every new or modified user story, review all its acceptance criteria against the local specification and recorded decisions, including criteria whose wording did not change. Recheck dependent stories when shared behavior changes.
- Add or update automated tests until every specified condition and outcome has an explicit assertion. Cover each applicable role, boundary, failure path and required side effect, including data that must remain unchanged. Exercise browser interactions in Playwright when the criterion depends on browser behavior.
- Cite the relevant story and criterion IDs in each new or changed acceptance test's comment. A test may cover several criteria, and several tests may jointly cover one criterion.
- Run the affected tests and the full suite with `python -m pytest -q`. Only mark a story complete when every criterion is fully covered by passing tests and the index reflects the results. Report any failing, skipped or unverified checks by story and criterion ID. Keep unresolved gaps visible and follow the existing scope and question rules.

## Maintain the user story index

- Keep [the user story implementation index](docs/user-story-index.md) in sync with the code and tests in the same change. Check it whenever you add, move, rename, delete or change code, tests or story dependencies.
- Use the IDs, titles and status in `docs/specs/05 User stories/`. Keep one linked entry per story and update the navigation table. Retain retired stories with their status, replacement references and any surviving tests. Identify unimplemented stories and gaps in test coverage explicitly.
- In the same change, reconcile each affected story's acceptance coverage table with the specification. Keep one row per criterion with its current ID and title, coverage status, direct links to the relevant test definitions and a short description of what they assert. Update the story's test list and remove obsolete mappings when criteria change or are renumbered.
- Use `Covered` only when passing tests demonstrate every required condition and outcome. Use `Partial` for incomplete evidence and `Missing` when no test exercises the criterion. Describe any outstanding checks or failures. Recalculate the per-story navigation counts and overall coverage totals, and update the missing criteria section. Verify that every new or modified story has zero partial and zero missing criteria before declaring it complete.
- Trace each affected path from its entry point through shared helpers, templates and browser scripts. Update every dependent story, including those outside the current epic. Keep the shared code section, file links, qualified function and method names, and test names consistent with the code comments and actual callers.
- Before delivery, verify that links resolve, named symbols exist and each listed test belongs to the indicated file. Compare the test lists with `python -m pytest --collect-only -q`, listing parameterized functions once per relevant story. Remove stale references and check that newly collected tests are mapped to the behavior they exercise.

## Questions and remarks

When information is missing, ambiguous or contradictory, check the project files and existing decisions first. Record unresolved items in [the question log](docs/questions.md). Include the source, the question or observation, and what depends on it. Reuse an existing entry when appropriate.

Present related questions together to the user. Pause work that depends on an answer and continue independent work. Record the answer and its source when resolved. Never treat silence as approval.

## Prepare IntelliJ IDEA

1. Check the architecture and existing build files for the required SDKs, versions, build tools, modules and local services. Do not infer a language or framework from the IDE.
2. Configure the specified tools and dependencies. Keep secrets and personal IDE settings out of version control.
3. Document prerequisites, project import, SDK selection, local configuration, service startup and build, run and test commands in the README.
4. Verify the setup from a clean checkout when available. Run the documented checks and verify IntelliJ import and execution where available. Report exactly what passed and what remains unverified. Keep setup separate from feature work.

## Deliver requested changes

Identify the story or change request and the requirements it covers. Add or update tests for the specified behavior. For fixes, reproduce the defect where possible and check for regression. Run the relevant build and tests. Summarize changes, verification results and any open questions by ID.
