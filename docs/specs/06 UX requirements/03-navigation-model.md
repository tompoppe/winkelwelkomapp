# 03 — Navigation model

[UX index](README.md) · [Screen directory](Screen%20layouts/README.md) · [Django routes](../../../src/config/urls.py)

## Destinations and permissions

Active approved accounts combine the grants of all current roles. The application uses one overview without a role selector. The sidebar order is Overzicht, Mijn gegevens, Planning, Gebruikers, Beheer, omitting unavailable links. Every signed-in user can open Mijn account and Uitloggen from the name disclosure.

| Destination | Volunteer alone | Coordinator alone | Administrator alone |
| --- | --- | --- | --- |
| Overzicht | Yes | Yes | Yes |
| Mijn gegevens | Own profile and tasks | — | — |
| Planning | Mijn planning, then full read-only view | Full planning and management | — |
| Gebruikers | Search and view | Search, view and assist | Search and view |
| Beheer | — | — | Accounts, roles and registrations |

A Volunteer who also coordinates starts in Mijn planning and can manage from Volledige planning. A Coordinator can open Account aanmaken from the Gebruikers card. Approval and role assignment are separate. See [role grants](../../../src/accounts/migrations/0003_roles.py), [directory access](../../../src/accounts/migrations/0006_directory_access.py) and [request checks](../../../src/accounts/access.py).

## Paths through the application

The diagram groups related states. Each link remains subject to the permissions above. Bracketed screen IDs in the [catalogue](Screen%20layouts/README.md) resolve the individual forms, confirmations and outcomes.

```mermaid
flowchart TD
    Login["Inloggen"] --> Register["Account aanmaken"]
    Register --> Login
    Login --> Reset["Wachtwoord vergeten?"]
    Reset --> Mail["Controleer je mailbox"]
    Mail --> Token["Resetlink controleren"]
    Token --> Password["Nieuw wachtwoord kiezen"]
    Token --> Expired["Ongeldige of verlopen link"]
    Expired --> Reset
    Password --> Login
    Login --> Home["Overzicht"]
    Header["Naam in header"] --> Account["Mijn account"]
    Header --> Logout["Uitloggen"]
    Logout --> Login
    Account --> Home
    Home --> Register
    Home --> Profile["Mijn gegevens"]
    Profile --> Availability["Beschikbaarheid en maandlimiet"]
    Profile --> Tasks["Taken"]
    Profile --> Mine["Mijn planning"]
    Home --> People["Gebruikers zoeken"]
    People --> Read["Profiel per huidige rol"]
    Read --> Assist["Vrijwilliger helpen"]
    Assist --> Edit["Beschikbaarheid of Taken voor vrijwilliger"]
    Edit --> Assisted["Planning van vrijwilliger en volledige planning, alleen lezen"]
    Assist --> People
    Home --> Admin["Beheer"]
    Admin --> Queue["Registraties"]
    Queue --> Review["Registratie beoordelen"]
    Admin --> User["Gebruiker beheren"]
    User --> Role["Rol toevoegen of verwijderen"]
    User --> Delete["Account verwijderen of anonimiseren"]
    Home --> Plan["Planning"]
    Plan --> Mine
    Plan --> Full["Volledige planning"]
    Mine <--> Full
    Full --> Add["Activiteit toevoegen"]
    Full --> Activity["Activiteit beheren"]
    Activity --> Changes["Datum, tijd, bezetting of verwijdering"]
    Full --> Assignment["Toewijzen, vervangen of verwijderen"]
    Full --> Check["Controleresultaten"]
    Full --> Issues["Waarschuwingen bij activiteit"]
    Check --> Warning["Waarschuwingen bij toewijzing"]
    Issues --> Warning
    Warning --> Assignment
    Full --> Report["Planningsrapport"]
    Report --> Compare["Controle en vergelijking"]
    Compare --> Inspect["Waarschuwingen alleen lezen"]
    Compare --> Ready["Voorbeeld en download"]
    Ready --> Restart["Niet meer beschikbaar"]
    Restart --> Report
```

## Context and return paths

- [Overzicht](Screen%20layouts/S09-overview.md) links directly to the user’s assignments and, for Administrators, the registration queue. Beheer itself opens the administrative user list. Gebruikers opens the separate directory.
- Directory results omit the viewer. Only current role links open profiles. Alle gebruikers restores the search and focus. Volunteer profiles have Beschikbaarheid and Taken. The editable profile links to Toewijzingen in its footer. The [standalone limit form](Screen%20layouts/S28-limits.md) remains directly addressable.
- [Assistance](Screen%20layouts/S29-assist.md) carries the selected identity through both schedule tabs. The Planning navigation link uses the assisted route while in this context. Stoppen and Andere vrijwilliger kiezen lead to the directory. Management and reports are absent from assisted schedules.
- [Planning](Screen%20layouts/S35-planning.md) preserves list context for management and review returns. Warning detail can return to the originating category. [Report warning detail](Screen%20layouts/S54-report-warning.md) returns to report results.
- Unauthenticated protected requests return to login. Missing grants can end the session. Insufficient permission can show [Geen toegang](Screen%20layouts/S11-denied.md). The browser refreshes access on focus and polls every two seconds when an access version is present.
