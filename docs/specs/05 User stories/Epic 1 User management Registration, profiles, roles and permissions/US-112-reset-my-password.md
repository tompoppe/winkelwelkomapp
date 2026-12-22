# US-112 — Reset my forgotten password

## User story

As a registered user who has forgotten my password, I want to reset it through a link sent to my login email so that I can sign in again.

## Description

1. On **Inloggen**, select **Wachtwoord vergeten?**.
2. Enter my login email and select **Resetlink versturen**.
3. The application sends a password-reset email to my registered address.
4. I receive the email and select **Wachtwoord opnieuw instellen**.
5. I enter a new password and select **Wachtwoord opslaan**.
6. I return to **Inloggen** and sign in with my new password.

## Preconditions

- The reset option is available without signing in.
- To complete the reset, I need access to the mailbox associated with my account.

## Acceptance criteria

### AC-01 — Request a reset

- **Given** I am on the login screen
- **When** I select **Wachtwoord vergeten?**
- **Then** I can enter my login email and request a reset without entering my current password. A missing or malformed email prompts me to correct it before submission.

### AC-02 — Receive the email

- **Given** I submit a registered login email
- **When** the application processes my request
- **Then** it sends a message to that mailbox with a single-use link for my account. The link expires 24 hours after the application issues it. The email states the validity period and explains how to ignore an unsolicited request. Requesting or opening the link leaves my password and active sessions unchanged.

### AC-03 — Choose a new password

- **Given** I received the email
- **When** I select the valid link
- **Then** I can choose a new password without supplying the old one. If the password fails the applicable requirements, I see how to correct it and can try again.

### AC-04 — Save and sign in

- **Given** I have entered a valid new password
- **When** I select **Wachtwoord opslaan**
- **Then** the app changes my password, invalidates the link, immediately ends all active sessions for my account on every device and displays “Je wachtwoord is gewijzigd. Log in met je nieuwe wachtwoord.” The old password no longer works. I must sign in again with the new password on each device. Normal login and role checks still apply.

### AC-05 — Protect account privacy

- **Given** I submit a correctly formatted email address
- **When** the request is accepted
- **Then** the app displays “Als dit e-mailadres bij ons bekend is, ontvang je een e-mail met een resetlink.” An unknown address receives no reset email.

### AC-06 — Recover from an unusable link

- **Given** the link is invalid, expired or already used
- **When** I open it or attempt to save a password with it
- **Then** my password and active sessions remain unchanged. The app displays “Deze link is ongeldig of verlopen.” and offers **Nieuwe resetlink aanvragen**.

### AC-07 — Link expires while the reset form is open

- **Given** I opened a valid reset link before it expired
- **When** I select **Wachtwoord opslaan** 24 hours or more after the link was issued
- **Then** the application checks the link again and follows AC-06. Opening the form does not extend the validity period.

### AC-08 — Require a fresh login on every device

- **Given** my account is signed in on multiple devices
- **When** I successfully reset my password
- **Then** no existing session can access protected content or perform an action. This includes any session on the device used for the reset. Other users’ sessions remain active.

## Related specifications

- [US-111 — Log in to the shared landing page](https://drive.google.com/open?id=1Aep9tAZ2XVcOJIpQS46Cd9B3XagWOxw9)
- [UX-111 — Inloggen and password reset entry point](https://drive.google.com/open?id=1BXKrvDpmr5SaqqdGhdWLaALWmd-fCrJW)
