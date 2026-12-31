from email import policy
from email.parser import BytesParser
from io import StringIO
from smtplib import (
    SMTPAuthenticationError,
    SMTPDataError,
    SMTPRecipientsRefused,
    SMTPServerDisconnected,
)
from socket import gaierror
from unittest.mock import patch

import pytest
from django.core.management import call_command
from django.core.management.base import CommandError


# US-112 — Exercise SMTP delivery and failure handling without contacting a real mail server.
def mock_gmail(protocol="SMTP"):
    return patch(f"smtplib.{protocol}", **{"return_value.esmtp_features": {"auth": "PLAIN LOGIN"}})


# Supports US-112 AC-02 — Verify that preview stays local even when Gmail credentials are
# configured.
def test_preview_stays_local_with_gmail_configured(settings, tmp_path):
    settings.EMAIL_FILE_PATH = tmp_path
    settings.EMAIL_HOST_USER = "sender@example.org"
    settings.EMAIL_HOST_PASSWORD = "abcdefghijklmnop"
    settings.EMAIL_BACKEND = "config.mail.GmailBackend"
    with mock_gmail() as smtp:
        call_command("mail_demo")
    smtp.assert_not_called()
    file, = tmp_path.glob("*.eml")
    assert file.stat().st_mode & 0o077 == 0
    message = BytesParser(policy=policy.default).parsebytes(file.read_bytes())
    assert message["Subject"] == "Winkel Welkom – Testmail"
    assert message["To"] == "demo@example.invalid"
    assert "Je hoeft niets te doen" in message.get_content()
    assert settings.EMAIL_HOST_PASSWORD not in message.as_string()


# Supports US-112 AC-02 — Explicit Gmail delivery defaults to the configured sender as recipient.
def test_gmail_self_send(settings):
    settings.EMAIL_HOST_USER = ""
    settings.EMAIL_HOST_PASSWORD = ""
    address = "sender@example.org"
    output = StringIO()
    with (
        patch("builtins.input", return_value=address),
        patch("accounts.management.commands.mail_demo.getpass", return_value="abcd efgh ijkl mnop"),
        mock_gmail() as smtp,
    ):
        call_command("mail_demo", "--gmail", stdout=output)
    assert smtp.call_args.args == ("smtp.gmail.com", 587)
    client = smtp.return_value
    assert [call[0] for call in client.method_calls][:4] == [
        "starttls", "ehlo_or_helo_if_needed", "auth", "sendmail"
    ]
    assert client.starttls.call_args.kwargs["context"].check_hostname
    client.auth.assert_called_once_with("PLAIN", client.auth_plain)
    assert client.user == address and client.password is None
    sender, recipients, data = client.sendmail.call_args.args
    assert sender == address and recipients == [address]
    assert b"abcdefghijklmnop" not in data
    assert "abcdefghijklmnop" not in output.getvalue()


# Supports US-112 AC-02 — Surface SMTP rejection without treating it as successful submission.
def test_gmail_rejection(settings):
    settings.EMAIL_HOST_USER = "sender@example.org"
    settings.EMAIL_HOST_PASSWORD = "abcdefghijklmnop"
    with mock_gmail() as smtp:
        smtp.return_value.auth.side_effect = [
            SMTPAuthenticationError(535, b"denied"), SMTPServerDisconnected()
        ]
        with pytest.raises(CommandError, match="rejected authentication"):
            call_command("mail_demo", "--gmail")
        smtp.return_value.auth.assert_called_once()
        smtp.return_value.sendmail.assert_not_called()


# Supports US-112 AC-02 — Distinguish mail failures by connection stage for troubleshooting.
@pytest.mark.parametrize(
    "method, error, expected",
    [
        ("starttls", TimeoutError(), "timed out"),
        ("auth", SMTPServerDisconnected("private"), "during authentication"),
        ("auth", SMTPAuthenticationError(535, b"5.7.8 private"), "SMTP 535 5.7.8"),
        ("sendmail", SMTPDataError(550, b"5.7.1 private"), "message submission"),
        ("sendmail", SMTPRecipientsRefused({"private@example.org": (550, b"5.1.1 private")}),
         "SMTP 550 5.1.1"),
    ],
)
def test_gmail_diagnostics(settings, method, error, expected):
    settings.EMAIL_HOST_USER = "private@example.org"
    settings.EMAIL_HOST_PASSWORD = "abcdefghijklmnop"
    with mock_gmail() as smtp:
        getattr(smtp.return_value, method).side_effect = error
        with pytest.raises(CommandError) as caught:
            call_command("mail_demo", "--gmail")
    result = str(caught.value)
    assert expected in result
    assert "private" not in result and "outbox" not in result
    assert settings.EMAIL_HOST_PASSWORD not in result


# Supports US-112 AC-02 — Identify a name resolution failure before authentication.
def test_dns_failure(settings):
    settings.EMAIL_HOST_USER = "sender@example.org"
    settings.EMAIL_HOST_PASSWORD = "abcdefghijklmnop"
    with patch("smtplib.SMTP", side_effect=gaierror()):
        with pytest.raises(CommandError, match="Cannot resolve smtp.gmail.com"):
            call_command("mail_demo", "--gmail")


# Supports US-112 AC-02 — Separate local outbox errors from SMTP delivery errors.
def test_local_error_is_separate(settings, tmp_path):
    settings.EMAIL_FILE_PATH = tmp_path / "file"
    settings.EMAIL_FILE_PATH.touch()
    with pytest.raises(CommandError, match="Local outbox write failed"):
        call_command("mail_demo")


# Supports US-112 AC-02 — A failed disconnect after acceptance must not encourage duplicate
# delivery.
def test_quit_failure_after_acceptance(settings):
    settings.EMAIL_HOST_USER = "sender@example.org"
    settings.EMAIL_HOST_PASSWORD = "abcdefghijklmnop"
    output = StringIO()
    with mock_gmail() as smtp:
        smtp.return_value.quit.side_effect = TimeoutError()
        call_command("mail_demo", "--gmail", stdout=output, stderr=StringIO())
        smtp.return_value.sendmail.assert_called_once()
    assert "accepted" in output.getvalue()


# Supports US-112 AC-02 — Check encrypted connection setup for the implicit TLS port.
def test_implicit_tls(settings):
    settings.EMAIL_HOST_USER = "sender@example.org"
    settings.EMAIL_HOST_PASSWORD = "abcdefghijklmnop"
    with mock_gmail("SMTP_SSL") as smtp:
        call_command("mail_demo", "--gmail", "--port", "465")
    assert smtp.call_args.args == ("smtp.gmail.com", 465)
    assert smtp.call_args.kwargs["context"].check_hostname
    smtp.return_value.starttls.assert_not_called()
    smtp.return_value.auth.assert_called_once()
    smtp.return_value.sendmail.assert_called_once()


# Supports US-112 AC-02 — Refuse to submit credentials before encryption is established.
def test_no_credentials_without_tls(settings):
    settings.EMAIL_HOST_USER = "sender@example.org"
    settings.EMAIL_HOST_PASSWORD = "abcdefghijklmnop"
    with mock_gmail() as smtp:
        smtp.return_value.starttls.side_effect = SMTPServerDisconnected()
        with pytest.raises(CommandError, match="during STARTTLS"):
            call_command("mail_demo", "--gmail")
        smtp.return_value.auth.assert_not_called()
        smtp.return_value.sendmail.assert_not_called()


# Supports US-112 AC-02 — Honour a single explicitly requested test recipient.
def test_external_recipient(settings):
    settings.EMAIL_HOST_USER = "sender@example.org"
    settings.EMAIL_HOST_PASSWORD = "abcdefghijklmnop"
    with mock_gmail("SMTP_SSL") as smtp:
        call_command("mail_demo", "--gmail", "--port", "465", "--to", "test@example.net")
    client = smtp.return_value
    client.sendmail.assert_called_once()
    sender, recipients, data = client.sendmail.call_args.args
    assert sender == client.user == "sender@example.org"
    assert recipients == ["test@example.net"]
    message = BytesParser(policy=policy.default).parsebytes(data)
    assert message["To"] == "test@example.net"
    assert message["From"] == sender


# Supports US-112 AC-02 — Reject malformed destinations before opening an SMTP connection.
@pytest.mark.parametrize("recipient", ["", "invalid", "a@example.org,b@example.org",
                                       "a@example.org\r\nBcc: other@example.org"])
def test_invalid_recipient_rejected_before_connection(recipient):
    with mock_gmail() as smtp, pytest.raises(CommandError, match="valid recipient"):
        call_command("mail_demo", "--gmail", "--to", recipient)
    smtp.assert_not_called()


# Supports US-112 AC-02 — A recipient alone must never opt the command into network delivery.
def test_recipient_requires_explicit_send():
    with pytest.raises(CommandError, match="requires --gmail"):
        call_command("mail_demo", "--to", "test@example.net")
