# Development project

Implement the project specifications and technical architecture incrementally. The current priority is a reproducible development environment for IntelliJ IDEA. User stories and UX are still pending.

## Scope of work

- Read the current request and the relevant local copies of Google Drive documents in `docs/specs/`. Check the architecture, applicable requirements and recorded decisions before making changes.
- Treat copied documents as reference material. Keep remarks and decisions separate so a refreshed copy cannot overwrite them.
- Implement a feature only when explicitly instructed to implement a user story. Make fixes and changes only when explicitly requested. A new or updated specification alone never starts implementation.
- Keep changes within the requested scope. Do not invent stories, acceptance criteria, screen layouts, interactions or technical decisions.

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
