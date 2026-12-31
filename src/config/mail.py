import smtplib
from pathlib import Path
from tempfile import NamedTemporaryFile

from django.conf import settings
from django.core.mail.backends.base import BaseEmailBackend
from django.core.mail.backends.smtp import EmailBackend
from django.utils.functional import cached_property


# US-112 — Allow local recovery tests to inspect the full reset link without contacting an SMTP
# server.
class LocalOutbox(BaseEmailBackend):
    """Keep local messages outside the repository, one private file per email."""

    # US-112 — Write each addressed message to a private file. The delivery count tells recovery
    # whether to retain the link.
    def send_messages(self, email_messages):
        directory = Path(settings.EMAIL_FILE_PATH)
        directory.mkdir(mode=0o700, parents=True, exist_ok=True)
        count = 0
        for message in email_messages:
            if not message.recipients():
                continue
            data = message.message().as_bytes(linesep="\r\n")
            with NamedTemporaryFile(dir=directory, suffix=".eml", delete=False) as file:
                file.write(data)
                self.last_path = Path(file.name)
            count += 1
        return count


# US-112 — Track the connection stage for mail_demo diagnostics while recovery callers can
# request silent delivery failures.
class GmailBackend(EmailBackend):
    stage = "connection"

    # US-112 — Require an encrypted connection before authentication and close partially
    # established connections on failure.
    def open(self):
        if self.connection is not None:
            return False
        if not (self.use_tls or self.use_ssl):
            raise ValueError("Gmail requires TLS.")
        self.stage = "connection and TLS" if self.use_ssl else "connection"
        client = None
        try:
            options = {"context": self.ssl_context} if self.use_ssl else {}
            client = self.connection_class(self.host, self.port, timeout=self.timeout, **options)
            if self.use_tls:
                self.stage = "STARTTLS"
                client.starttls(context=self.ssl_context)
            self.stage = "encrypted SMTP greeting"
            client.ehlo_or_helo_if_needed()
            if "PLAIN" not in client.esmtp_features.get("auth", "").split():
                raise smtplib.SMTPNotSupportedError("Gmail did not advertise AUTH PLAIN.")
            if self.username and self.password:
                self.stage = "authentication"
                # SMTP.login retries with LOGIN, which can hide the first rejection.
                client.user, client.password = self.username, self.password
                try:
                    client.auth("PLAIN", client.auth_plain)
                finally:
                    client.password = None
            self.connection = client
            return True
        except OSError:
            if not self.fail_silently:
                raise
        finally:
            if client is not None and self.connection is None:
                client.close()

    # US-112 — Keep Django's configured trust store when populated and fall back to the system
    # bundle only when empty.
    @cached_property
    def ssl_context(self):
        context = super().ssl_context
        # Some python.org installations on macOS have no default CA bundle.
        bundle = Path("/etc/ssl/cert.pem")
        if not context.get_ca_certs() and bundle.is_file():
            context.load_verify_locations(cafile=str(bundle))
        return context
