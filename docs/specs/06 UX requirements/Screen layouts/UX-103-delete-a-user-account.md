# UX-103 — Account verwijderen of anonimiseren

**User role** — an Administrator  
**Related story** — [US-103](https://docs.google.com/document/d/160P_1Fn5ZK3r83aQ0aPR0EVx0ap615E3/edit?usp=drivesdk&ouid=116132984894844860500&rtpof=true&sd=true) · BR-009, BR-010, BR-011, BR-013

**UX references** — [Epic 1 index](https://drive.google.com/open?id=1EK3uqAU-GP5Vn0u9EJh6AmeP8bGlfyZ-) · [Design system](https://drive.google.com/open?id=1Rkh-aa6VDzCGqO-00MqtU77HzQTazCF9) · [Application layout JPG](https://drive.google.com/open?id=1tsSpAbuVcnd9hZ-gRSp0TLP3ly0isGka)  
**Related screens** — [UX-105 — Rol verwijderen](https://drive.google.com/open?id=1qFobQzV5trrv3UxM7NOvubCy5SiOvN9h) · [UX-108 — Mijn account](https://drive.google.com/open?id=1lQclfm5bWbXMiGg8tByG0cEyOngyz3ED)

## User goal

End a user’s access and remove their personal details while preserving any linked assignments.

## Entry and exit

Open an account from Gebruikers. Show the name and roles, explain the applicable outcome and focus Annuleren first. Keep other users’ login emails private. Allow the Administrator to select their own account if another Administrator remains.

## Layout and wireframes

The first two images show deletion without assignments. The other pairs show anonymisation and the safeguard for the last Administrator.

Show Gebruikers context, then the heading, fields in table order, feedback and actions. Use the signed-in sidebar only after authentication. On narrow screens move navigation into Menu, stack labels above values and expand actions to full width.

| View | Wireframe | State |
| --- | --- | --- |
| Desktop | [Desktop](https://drive.google.com/file/d/18MaFygQgEbTE6MVRvmAtBqIrj4Ix04J9/view?usp=drivesdk) | Noor verliest toegang. Alle accountgegevens worden definitief verwijderd. De naam en het e-mailadres komen vrij voor hergebruik. |
| Mobile | [Mobile](https://drive.google.com/file/d/1w48KqCWyh1xxBeus2V4mxkpyD4--jB72/view?usp=drivesdk) | Same selection and feedback |
| Linked assignments | [Desktop](https://drive.google.com/file/d/1E5ls298dpCJdQjki_IpFh_spNmlQcaUd/view?usp=drivesdk) · [Mobile](https://drive.google.com/file/d/1cQ0R90ScBMZh-PIpogAkJHlnknfc4Bm0/view?usp=drivesdk) | Profiel anonimiseren |
| Last Administrator | [Desktop](https://drive.google.com/file/d/1LUObt2dEPsawXRaU3OE_y_TrO4uA0mHz/view?usp=drivesdk) · [Mobile](https://drive.google.com/file/d/1LvSD0VlZYH6CuhZ_wzr2nSn9y7WRtkIW/view?usp=drivesdk) | Dit is de laatste beheerder. Je kunt dit account niet verwijderen of anonimiseren. |

## Interactions

Use the first matching row. Any past, current or future assignment counts.

| Condition | Message | Available action |
| --- | --- | --- |
| Last Administrator, with or without assignments | Dit is de laatste beheerder. Je kunt dit account niet verwijderen of anonimiseren. | Terug |
| Linked assignments | Dit account heeft toewijzingen. Noor verliest toegang. De naam en het e-mailadres worden vervangen door fictieve gegevens. De toewijzingen blijven bestaan. De oorspronkelijke naam en het e-mailadres blijven gereserveerd. | Profiel anonimiseren |
| No linked assignments | Noor verliest toegang. Alle accountgegevens worden definitief verwijderd. De naam en het e-mailadres komen vrij voor hergebruik. | Account verwijderen |

Use the selected person’s name in place of Noor. For self-removal, address the Administrator directly and add “Je wordt uitgelogd.” Offer Annuleren alongside either confirmation action. Cancelling returns to the unchanged account.

## Screen states

Recheck Administrator access, the number of remaining Administrators and linked assignments on submission. If removal is now blocked, stop and explain why. If the outcome changes, show the revised consequences and require a new confirmation. Never apply a different action under the original confirmation.

After success, return to Gebruikers and announce “Account verwijderd” or “Profiel geanonimiseerd” as appropriate. For self-removal, end the session and return to Inloggen. Use the dummy name on subsequent views of retained records and in new reports. Previously downloaded reports remain unchanged.

Announce loading and prevent repeat submission while pending. For a network failure show Probeer opnieuw and verify current data before retrying. On denied access clear restricted content and offer a safe return.

## Accessibility

Use semantic headings and persistent labels. Follow visual order by keyboard with visible focus and 44 px targets. Associate errors with fields and focus the first invalid field. Announce blocking feedback as an alert and success as a status. Support reflow at 320 CSS px.

## Acceptance checks from US-103

### AC-01 — Delete an account without assignments

- **Given** the account has no linked assignments and is eligible for removal
- **When** the Administrator confirms deletion
- **Then** the application deletes the account, its credentials, roles, linked profiles and availability. It retains no data for that account. The former user loses access under every role. Other accounts keep their permissions.

### AC-02 — Deny unauthorised removal

- **Given** a user lacks the Administrator role
- **When** the user requests deletion or anonymisation
- **Then** the application refuses the request and leaves the account and all linked data unchanged.

### AC-03 — Protect the last Administrator

- **Given** the selected account belongs to the last Administrator
- **When** removal is requested
- **Then** the application blocks both deletion and anonymisation, even if the account has linked assignments. The Administrator retains access and all data remains unchanged.

### AC-04 — Anonymise an account with assignments

- **Given** the account is eligible for removal and has at least one past, current or future assignment
- **When** the Administrator confirms anonymisation
- **Then** the application keeps the account and its links, replaces the original name and login email with unique dummy values and ends the former user’s access under all roles. The dummy email must pass format validation. Other accounts keep their permissions.

### AC-05 — Preserve planning links without displaying the original identity

- **Given** the application has anonymised an account
- **When** a user views linked availability or assignments, or generates a new planning report
- **Then** the records remain linked to the same account. The former user never appears in user lists or search results, and nobody can open their profiles, even by direct link. Wherever the person’s name appears, the application uses the dummy name. The login email stays private. Past and future assignments remain in place. Previously downloaded reports remain unchanged.

### AC-06 — Remove one’s own account

- **Given** another Administrator will remain
- **When** an Administrator requests removal of their own account
- **Then** the same assignment and confirmation rules apply. After the confirmed action succeeds, the application ends the Administrator’s session.

### AC-07 — Confirm the specific action

- **Given** the Administrator has selected an eligible account
- **When** the application determines the outcome
- **Then** it identifies the account, explains the consequences and requires explicit confirmation of either deletion or anonymisation. Cancelling leaves all data and access unchanged. If the required action changes before confirmation, the application must obtain fresh confirmation for that action.

### AC-08 — Reuse the original name or login email

- **Given** an Administrator has completed deletion or anonymisation
- **When** someone tries to register with the original name or login email
- **Then** deletion releases both values for reuse, subject to normal registration checks. After anonymisation, both original values remain unavailable for registration. The application must enforce this restriction without exposing the original values on the profile.
