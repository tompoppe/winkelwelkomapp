# Localization requirements

## Specification and implementation language

- All specifications shall be written in English.
- Source code, database schemas and API definitions shall use English terminology.
- Domain terminology shall be consistent with the domain glossary.

## Application language

- The application shall use Dutch (Belgium – `nl-BE`).
- All user-facing content shall be in Dutch, including navigation, labels, validation messages, notifications and emails.
- Dutch terminology shall be consistent with the domain glossary.

## Regional conventions

- Date format: `dd/MM/yyyy`
- Time format: `HH:mm`
- First day of the week: Monday
- Time zone: `Europe/Brussels`
- Decimal separator: comma

## Technical requirements

- User-facing text shall be maintained separately from application logic.
- Translation resources shall be centralized.
- The application architecture shall allow additional languages to be introduced without modifying business logic.

Multilingual support is not required in the initial release.
