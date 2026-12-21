# Technical architecture

**Project:** Winkel Welkom  
**Status:** Proposed architecture for discussion  
**Date:** 21 December 2026

## 1. Objectives and scope

- Develop and validate the application locally on a standalone computer without requiring internet services at runtime. Internet access during development, dependency installation and software updates is acceptable.
- Deploy the same application later to an internet-accessible server, so Volunteers and Coordinators can use a standard browser from home or at the shop.
- Use Python and SQLite, retain control of the source code and data, and minimise hosting costs, maintenance effort and vendor lock-in.
- Keep the application modular and portable. Do not depend on proprietary application builders, managed databases or any particular authentication provider. Make authentication pluggable; release one uses local email-and-password authentication only.
- Provide a Dutch-language, responsive web application. Specifications and technical documentation remain in English; the visual design follows the Winkel Welkom website and agreed UX requirements.

This document describes the proposed technical solution, not new functional requirements. The product vision, domain model, role and permission matrix, business rules and user stories remain authoritative. Where this document describes a technical mechanism for a deferred feature, that mechanism is a proposal rather than an expansion of the agreed release scope.

## 2. Architecture overview

### 2.1 Architecture style

Use a **modular monolith**: a single deployable Python web application, with separate functional modules and an embedded relational database.

- Django handles HTTP requests, forms, sessions, authentication, permissions, templates, database access and migrations.
- HTMX and locally packaged JavaScript allow dynamic screen updates without requiring a separate frontend or REST API.
- Business rules and authorisation are enforced on the server, independently of the presentation layer.
- SQLite stores application configuration, domain data and user account information on the same host as the application.
- Manual planning and validation are supported in the first release. Automated planning can be added later within the existing application architecture.

A microservice architecture, separate React frontend, separate API server and dedicated database server are not required for the initial scale.

### 2.2 Logical architecture

```mermaid
flowchart TD
    V["Volunteer browser"]
    C["Coordinator browser"]
    A["Administrator browser"]
    V --> WEB
    C --> WEB
    A --> WEB
    subgraph APP["Single Django application"]
        WEB["Presentation: templates, Bootstrap, HTMX"]
        WEB --> AUTH["Authentication and authorisation"]
        AUTH --> USE["Application services / use cases"]
        USE --> VOL["Volunteer management"]
        USE --> ACT["Activity management and configuration"]
        USE --> PLAN["Planning, assignments and validation"]
        USE --> REP["Reporting"]
        VOL --> ORM["Django ORM"]
        ACT --> ORM
        PLAN --> ORM
        REP --> ORM
    end
    ORM --> DB[("SQLite")]
    DB --> BACK["Consistent database backups"]
```

### 2.3 Technology stack

| Component | Proposed technology |
| --- | --- |
| Programming language | Python |
| Application framework | Django LTS |
| Frontend | Django Templates, HTML, CSS, Bootstrap, HTMX |
| Dynamic UI components | JavaScript where needed |
| Database | SQLite |
| Persistence | Django ORM and database migrations |
| Authentication | Pluggable Django authentication layer with a custom User model; local email and password only in release one |
| Authorisation | Django Groups, custom permissions and server-side scope checks |
| Development environment | MacBook Air M1; Docker or Python virtual environment |
| Production OS | Ubuntu LTS (Linux) |
| Production packaging | Docker Engine and Docker Compose |
| WSGI application server | Gunicorn on Linux; Waitress is an alternative for native Windows hosting |
| Reverse proxy / HTTPS | Caddy |
| Testing | pytest / pytest-django |
| Source control | Git |
| Backup | SQLite Online Backup API, protected separate backup storage |

Select supported software versions and pin application dependencies when implementation starts. All runtime web assets and libraries must be bundled locally; the web interface must not depend on third-party CDNs, hosted fonts, analytics or remote APIs.

## 3. Application design

### 3.1 Functional modules

| Module | Responsibility |
| --- | --- |
| Accounts | User accounts, login, sessions, role assignments and permission enforcement |
| Volunteers | Volunteer profiles, eligible task types, availability and monthly commitments |
| Activities | Activity/task definitions, scheduled activities and activity-specific staffing |
| Planning | Manual planning, assignments, monthly assignment comparison and staffing views |
| Validation | Blocking business constraints, non-blocking warnings and shortages |
| Reporting | Generate the current planning report for a selected period |

Configuration is database-backed. In release one, no dedicated activity/task configuration GUI is required. Technical configuration procedures should validate the relevant invariants rather than depend on unrestricted manual edits to live database tables.

### 3.2 Layer responsibilities

| Layer | Responsibility |
| --- | --- |
| Presentation | Render pages and forms; provide Dutch feedback, responsive planning views and navigation |
| Application | Execute use cases and user stories, authorise actions and coordinate transactions |
| Domain | Implement business logic and distinguish blocking constraints from warnings |
| Persistence | Relational models, constraints, queries and migrations |

For example, the GUI may guide a Coordinator toward eligible volunteers and display a task's staffing count, but only server-side rules may authorise an assignment. The eligibility check, staffing check and assignment write must be executed consistently within a transaction.

Keep domain logic separately testable and traceable to the IDs in the business rules specification (e.g. BR-002 for duplicate activities).

### 3.3 Indicative source code structure

```text
winkelwelkom/
├── config/
├── accounts/
├── volunteers/
├── activities/
├── planning/
├── validation/
├── reporting/
├── templates/
├── static/
├── tests/
├── manage.py
├── requirements.txt
├── Dockerfile
├── compose.yaml
├── compose.production.yaml
├── Caddyfile
└── scripts/
    ├── deploy.sh
    ├── backup.sh
    └── restore.sh
```

The Python module layout is illustrative. The deployment scripts are deliverables to be implemented and tested, not existing tools.

## 4. Data architecture

### 4.1 SQLite

SQLite is appropriate for the expected small-scale, single-server workload. It requires no independent database service and supports multiple application users through Django.

- The database resides on a persistent local filesystem accessible only to the application and authorised technical operators.
- Enable foreign key enforcement and database constraints for mandatory and unique fields.
- Consider Write-Ahead Logging (WAL) to improve read/write concurrency. SQLite still serialises writers; keep write transactions short and test competing writes, timeout and retry handling.
- Implement blocking invariants using database constraints where appropriate and transactional application logic elsewhere. For example, identify duplicate activities using the original definition identity and start/end timestamps; enforce staffing limits atomically and retain the distinction between blocking constraints and warnings.
- Retain the copied activity/task data and original source identities required by the domain model, including where configuration is retired or removed.
- Store and compare dates/times consistently. Use the Europe/Brussels time zone for calendar-day and month attribution; install time-zone data locally and test daylight-saving transitions.
- Do not use a network filesystem or a Google Drive-synchronised folder as the live database location.

Django ORM and migrations should isolate the application from unnecessary SQLite-specific SQL. If sustained concurrent writes or availability requirements exceed SQLite's capabilities, migration to PostgreSQL can be evaluated without redesigning the entire application.

### 4.2 Data separation

Development, validation and production have independent databases and credentials.

- Use synthetic or authorised anonymised test data during development and validation.
- Never deploy development/test database contents into production.
- Production data persists across application upgrades.
- Initialise production configuration using controlled seed data or authorised technical procedures; no existing spreadsheet migration is foreseen.
- Back up production data before schema migrations. Treat account data and backups as sensitive.

## 5. Authentication and authorisation

### 5.1 Pluggable authentication

**Architectural principle:** Make authentication pluggable, while keeping the application independent of any particular authentication provider.

- Separate identity verification from application authorisation, domain logic and planning data. Use Django's extensible authentication layer so that authentication mechanisms can be introduced or replaced without redesigning the application.
- Keep UserAccounts, roles, permissions and application sessions under Django's control. An authentication mechanism identifies the local UserAccount; it does not grant application roles or override permissions.
- In a future release, additional mechanisms (e.g. email OTP or third-party identity providers such as Auth0, using OpenID Connect) may be evaluated. An external identity, if supported in a later release, must be securely linked to an existing local UserAccount using a stable provider-specific identifier.

**Release one — local password authentication only**

- Use Django's local email-and-password authentication in both development/validation and production, without requiring any external identity provider or internet-dependent authentication service.
- Email OTP, third-party authentication, social login, passkeys and additional authentication factors are not included in release one. No alternative login mechanism is to be enabled.

- Define a custom Django User model from the start, using a mandatory, unique, format-validated email address as the login identifier.
- Every person has exactly one UserAccount, including Volunteers who do not use the application themselves.
- Store passwords as securely salted hashes using Django's password hashing framework; Argon2id is preferred.
- Use Django's server-managed sessions and secure session cookies for the browser application.
- Accounts not personally used should be incapable of authentication until enabled (e.g. an unusable password). This must not prevent use of the linked Volunteer record in planning.

A limited technical process to provision, revoke and recover login access is necessary before production. Dedicated account lifecycle workflows, including activation/deactivation and handling unused accounts, remain deferred under the functional specifications unless separately approved.

### 5.2 Role-based access control (RBAC)

Represent Volunteer, Coordinator and Administrator using Django Groups and explicit custom permissions.

- Roles are independent and cumulative. No role requires another role.
- A blank or negative permission grants nothing; deny access unless an assigned role explicitly grants the action and its scope.
- A Volunteer may maintain their own permitted data and consult planning and permitted volunteer profile fields.
- A Coordinator may organise planning and perform permitted volunteer functions on behalf of any Volunteer, using the Coordinator's own identity.
- An Administrator manages authorised account/access and configuration functions. The Administrator role does not automatically grant Volunteer or Coordinator permissions.
- Enforce action, object and field-level checks server-side for every affected view, form, download and endpoint. Hiding controls is not security.
- Permissions never override mandatory business constraints.

Refer to the users and roles permission matrix and BR-009, BR-010 and BR-013 for the precise requirements.

```mermaid
flowchart TD
    U["UserAccount: one per person"] --> AUTH["Pluggable authentication — release 1: local password"]
    AUTH --> RBAC["Evaluate cumulative role grants"]
    RBAC --> V["Volunteer"]
    RBAC --> C["Coordinator"]
    RBAC --> A["Administrator"]
    V --> CHECK["Check action, scope and field access"]
    C --> CHECK
    A --> CHECK
    CHECK --> RULE["Enforce business constraints"]
```

### 5.3 Account recovery without external services

Proposed minimal technical mechanism:

- Verify the user's identity through an agreed offline process.
- Generate a random, short-lived, single-use activation or recovery code; communicate it through a trusted channel, for example in person. This code is for setting or resetting a password, not an alternative login mechanism.
- Allow the user to select a new password. Never disclose or retrieve their existing password.
- Revoke active sessions when credentials or access are revoked as appropriate.
- Do not rely on email delivery, an SMS gateway or other internet services.

The detailed account provisioning, verification and recovery workflows require a separate release-scope decision. Email format validation does not establish mailbox ownership.

### 5.4 Email privacy and technical administration

The specifications require that an email address is visible only to its owner, including where another user holds Administrator or Coordinator permissions.

- Exclude other persons' email addresses from interfaces, reports, API responses, logs accessible to application users and delegated actions.
- Do not expose the unmodified Django administration interface or grant Django superuser privileges to ordinary application administrators.
- Distinguish application roles from privileged operating-system/database operators. An operator with unrestricted filesystem access can read the database directly; application-level permissions do not prevent this.
- Limit technical privileges, protect the database and backups, and define an account enrolment procedure consistent with owner-only email visibility.

### 5.5 Production security

Before internet-facing operation:

- Enforce HTTPS across the application with secure cookies and CSRF protection.
- Use production settings: DEBUG=False, restricted ALLOWED_HOSTS, a separate random secret key held outside source control, and correct proxy/TLS settings.
- Add login throttling, session expiry, secure credential recovery, and least-privilege permissions. Stronger authentication for privileged roles, such as offline TOTP, may be evaluated for a subsequent release; release one uses local passwords only.
- Expose only required web ports publicly; restrict SSH to authorised technical administration using key-based access. Never expose the SQLite file or Gunicorn port directly.
- Run the application with a dedicated non-root identity; keep dependencies and OS patched.
- Restrict log/backup access, avoid logging passwords, tokens or private email addresses, and verify authorisation using automated tests.

## 6. Deployment environments

### 6.1 Local development and validation

- Run the application on the MacBook Air M1 using a Python virtual environment or Docker Compose.
- Access the application through a local browser (localhost); optionally provide controlled local network access during validation.
- All application dependencies must be available locally once installed. No external runtime service may be necessary.
- Use local email-and-password authentication, test configuration and test data.
- Validate the complete workflow offline, including login, volunteer management, activity scheduling, assignments, warnings and report generation.

### 6.2 Production hosting options

| Option | Characteristics |
| --- | --- |
| Dedicated physical computer | Own hardware, internet router/firewall configuration, reachable public address, local electricity and connectivity, physical maintenance and backup responsibility |
| Small Linux VPS | Rented virtual machine, public IP, no shop router configuration, provider-managed physical infrastructure, self-managed application and OS |

A **small Linux VPS is recommended for production**, subject to provider choice, budget, data protection requirements and availability needs. An indicative initial sizing is 2 vCPUs, 4 GB RAM and 40 GB SSD; validate against measured usage and backup needs.

The same application can instead run on a suitable dedicated physical computer. A VPS is not a requirement and does not create application-level dependency on any specific provider.

### 6.3 Internet access and VPN option

Production users should access the public HTTPS endpoint using an ordinary browser. For example, if the organisation controls the domain, planning.winkelwelkom.be could be configured to point to the production server. The domain name is illustrative; no DNS change has been made.

- The Caddy reverse proxy exposes HTTPS on port 443 (port 80 is used for certificate validation/redirects where applicable).
- DNS and publicly trusted TLS certificate issuance/renewal require supporting internet infrastructure, unlike offline development.
- Gunicorn, SQLite and administrative services remain private.
- A self-hosted WireGuard VPN is an alternative for private access or privileged technical administration, not a requirement for normal volunteer access. It would require per-device configuration, a reachable endpoint and restricted routing/firewall rules. Public HTTPS is preferable for non-technical volunteers.

### 6.4 Production deployment architecture

```mermaid
flowchart TD
    DEV["Local development and validation: MacBook"]
    DEV --> GIT["Versioned Git release"]
    GIT -->|Deploy via SSH| HOST
    B["Volunteers / Coordinators / Administrators"]
    B -->|HTTPS via Internet| CADDY
    subgraph HOST["Production Linux VPS"]
        subgraph COMPOSE["Docker Compose"]
            CADDY["Container 1: Caddy"]
            CADDY -->|Private Docker network| WEB["Container 2: Gunicorn + Django"]
        end
        WEB --> DATA[("Persistent SQLite volume")]
        CADDY --> CERTS[("Persistent Caddy certificate/config data")]
        DATA --> BACKUP["Consistent backup"]
    end
    BACKUP --> SAFE["Protected separate backup storage"]
```

Docker Compose is recommended for a portable, reproducible single-server deployment. It needs only two containers: Caddy and the Python application. SQLite requires no separate container. Persist database and Caddy's certificate data outside replaceable containers. Protect and restrict those volumes.

A native Python virtual environment plus system services is an acceptable alternative. Docker packaging is optional during development but preferred for early deployment testing. Use target-compatible container images: the MacBook M1 is ARM64; a production Intel/AMD server is typically x86-64. Build on the target server or explicitly build and test for the target platform.

### 6.5 Environment-specific settings

| Setting | Development / validation | Production |
| --- | --- | --- |
| App code | Current version under development | Tagged, validated release |
| Database | Synthetic/test data | Separate operational SQLite database |
| Browser address | localhost / authorised validation network | Public HTTPS domain |
| Debug | Enabled only in isolated development | Disabled |
| Web server | Development server or local Compose | Gunicorn behind Caddy |
| Authentication | Local Django email and password only | Local Django email and password only |
| Secrets | Separate development values | Protected production values outside Git |
| Static assets | Local assets | Collect and serve bundled assets locally |
| Logging | Development detail | Restricted production logs |
| Connectivity | Offline capable after installation | Internet required for remote access, DNS and TLS |
| Backups | As appropriate to test work | Automated and independently recoverable |

## 7. Software deployment and release management

### 7.1 First deployment

1. Provision the Linux VPS and configure firewall, secure SSH access, Docker Engine and Docker Compose. Create a DNS entry for the approved domain.
2. Retrieve the tagged, validated release from Git or transfer a versioned installation package. Prepare production configuration, secrets and persistent storage.
3. Build or load the target-compatible application image. Collect static files using the agreed static-file serving setup.
4. Execute Django database migrations to initialise the schema. Run Django's production deployment checks, automated permission tests and relevant business-rule smoke tests.
5. Start the production services; configure and verify the HTTPS endpoint and automatic service restart after host reboots.
6. Bootstrap the initial authorised application administrator and activity/task configuration using controlled technical procedures. Verify access denial, authentication, planning, reporting and backup/restore.
7. Make the URL available to users only after acceptance checks pass.

Illustrative deployment commands (assuming the repository contains the specified Compose files, a `web` service, validated settings and correctly configured persistent storage):

```bash
docker compose -f compose.yaml -f compose.production.yaml build
docker compose -f compose.yaml -f compose.production.yaml run --rm web python manage.py migrate
docker compose -f compose.yaml -f compose.production.yaml run --rm web python manage.py check --deploy
docker compose -f compose.yaml -f compose.production.yaml up -d
```

These commands are not a complete production deployment; static asset preparation, security configuration, provisioning and acceptance tests must also be implemented.

### 7.2 Subsequent releases

```mermaid
flowchart TD
    A["Implement user stories locally"] --> B["Automated tests / functional validation"]
    B --> C["Tag validated Git release"]
    C --> D["Build target-compatible image"]
    D --> E["Start maintenance window; stop writes"]
    E --> F["Create and verify production backup"]
    F --> G["Execute database migrations"]
    G --> H["Restart with new application image"]
    H --> I{"Smoke tests passed?"}
    I -->|Yes| J["Resume production use"]
    I -->|No| K["Rollback or recover before resuming"]
```

- Start with a manual SSH-based procedure and automate it in a deployment script.
- Promote a validated tagged release; keep dependencies and image versions controlled.
- Preserve the database and all production configuration across container replacements.
- Stop writes before incompatible schema changes. The deployment procedure must fail safely and keep the application out of service if migrations or acceptance checks fail.
- Roll back to the previous image if compatible. If schema changes are incompatible, restoration of the pre-deployment database backup may be necessary; any later writes could be lost.
- Optional future improvement: GitHub Actions or another CI/CD process. Kubernetes and a multi-server cluster are unnecessary for release one.

## 8. Operational management

### 8.1 Backups and recovery

- Make automated daily consistent SQLite backups, plus a verified backup before each schema migration.
- Use SQLite's Online Backup API (available through Python) or another validated SQLite snapshot mechanism. Do not simply copy an open database file, especially in WAL mode.
- Store an encrypted copy on separate storage, not merely on the same VPS disk. Protect backup keys and production secrets separately.
- Back up application configuration, database and any necessary persistent application files. Define retention and access controls.
- Regularly test recovery on a replacement computer or isolated environment. Define acceptable data loss and recovery times before production.

### 8.2 Maintenance

- Maintain a supported OS and supported application dependencies, including security updates even when development/validation runs offline.
- Monitor available disk space, service status, errors, database locking and backup success.
- For a small user population, a single production instance is the starting architecture; availability during outages is not guaranteed. Establish a maintenance window, responsible technical operator and documented recovery procedure.
- Keep all application secrets and credentials outside Git. Avoid placing the live database in the source repository.

### 8.3 Portability

A move to another server or hosting provider requires the validated code or packaged images, a consistent database backup, production settings and secrets, and the required locally stored assets. Install the same runtime environment, restore and test before switching DNS. No proprietary database or identity provider migration is required for release one.

## 9. Testing and acceptance

| Test area | Examples |
| --- | --- |
| Offline functionality | Run after disconnecting internet; login, self-service, delegated functions, planning and report generation work |
| Domain and business rules | Blocking vs warning behaviour, activity uniqueness, staffing limits, eligibility and Belgian-local date attribution |
| Concurrency | Simultaneous assignment changes do not cause overstaffing or duplicate activities; SQLite locks handled appropriately |
| Access control and privacy | Every role and combined-role scenario, denied actions, own vs delegated data, owner-only email across UI and downloads |
| Deployment | Clean installation, local/production configuration separation, static assets, HTTPS and restart after reboot |
| Data preservation | Existing operational data survives application update and migration |
| Disaster recovery | Restore a consistent database and configuration on a clean environment |
| Usability | Dutch UI, responsive desktop/mobile web access, suitable for non-technical users |

## 10. Decisions to confirm before production

- Confirm hosting location/provider, resource sizing, budget and domain/subdomain.
- Confirm Docker as the deployment packaging choice, target CPU architecture and runtime versions.
- Agree the minimal technical account enrolment, access revocation and password recovery procedure, including email privacy. Local email-and-password authentication is the sole mechanism for release one; evaluation of alternative mechanisms and MFA is deferred to a future release.
- Agree how technical operators will access configuration and validate changes without violating domain invariants.
- Select the backup location, encryption/key management, retention, recovery objectives and operational owner.
- Confirm production data protection and retention arrangements, monitoring and security maintenance.

## 11. Technical references

- [Django deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/)
- [Django authentication customisation](https://docs.djangoproject.com/en/5.2/topics/auth/customizing/)
- [Django password management](https://docs.djangoproject.com/en/5.2/topics/auth/passwords/)
- [SQLite Write-Ahead Logging](https://www.sqlite.org/wal.html)
- [SQLite Online Backup API](https://www.sqlite.org/backup.html)
- [Docker Compose in production](https://docs.docker.com/compose/how-tos/production/)
- [Docker multi-platform builds](https://docs.docker.com/build/building/multi-platform/)
- [Caddy automatic HTTPS](https://caddyserver.com/docs/automatic-https)
- [WireGuard quick start (optional VPN)](https://www.wireguard.com/quickstart/)
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
