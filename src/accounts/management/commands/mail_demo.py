import re
import smtplib
import socket
import ssl
import warnings
from getpass import GetPassWarning, getpass

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.mail import EmailMessage
from django.core.management.base import BaseCommand, CommandError
from django.core.validators import validate_email
from django.template.loader import render_to_string

from config.mail import GmailBackend, LocalOutbox


# US-112 — Use the SMTP stage to distinguish configuration problems from rejected credentials in
# the diagnostic command.
def gmail_error(error, stage, port):
    """Keep SMTP diagnostics useful without printing addresses or server payloads."""
    if isinstance(error, smtplib.SMTPRecipientsRefused):
        code, reply = next(iter(error.recipients.values()), (None, b""))
        detail = "Gmail rejected the recipient."
    elif isinstance(error, smtplib.SMTPResponseException):
        code, reply = error.smtp_code, error.smtp_error
        if isinstance(error, smtplib.SMTPAuthenticationError):
            detail = "Gmail rejected authentication. Check the address and Google app password."
        elif isinstance(error, smtplib.SMTPSenderRefused):
            detail = "Gmail rejected the sender."
        else:
            detail = f"Gmail failed during {stage} ({type(error).__name__})."
    elif isinstance(error, ssl.SSLCertVerificationError):
        return f"Gmail TLS certificate verification failed (code {error.verify_code})."
    elif isinstance(error, ssl.SSLError):
        return f"Gmail TLS failed ({error.reason})."
    elif isinstance(error, socket.gaierror):
        return "Cannot resolve smtp.gmail.com. Check DNS and network access."
    elif isinstance(error, TimeoutError):
        return f"Gmail timed out during {stage} on port {port}."
    elif isinstance(error, smtplib.SMTPServerDisconnected):
        return f"Gmail disconnected during {stage} (SMTPServerDisconnected, port {port})."
    else:
        return f"Gmail failed during {stage} ({type(error).__name__}, smtp.gmail.com:{port})."

    enhanced = re.match(rb"([245]\.\d{1,3}\.\d{1,3})\b", reply) if isinstance(reply, bytes) else None
    status = f"{code} {enhanced[1].decode()}" if enhanced else str(code)
    return f"{detail} SMTP {status}"


# US-112 — Exercise the recovery mail transport independently. Actual delivery requires an
# explicit Gmail option.
class Command(BaseCommand):
    help = "Preview a Dutch test email locally or send one via Gmail."

    # US-112 — Keep delivery opt-in and allow testing either supported Gmail transport.
    def add_arguments(self, parser):
        parser.add_argument("--gmail", action="store_true", help="Send via Gmail.")
        parser.add_argument("--to", help="Single recipient. Defaults to the Gmail sender.")
        parser.add_argument("--port", type=int, choices=(465, 587), help="Gmail SMTP port.")

    # US-112 — Exercise delivery independently of reset tokens. Local previews never use
    # configured Gmail credentials.
    def handle(self, *args, **options):
        recipient = options["to"]
        if recipient is not None:
            if not options["gmail"]:
                raise CommandError("--to requires --gmail.")
            try:
                validate_email(recipient)
            except ValidationError:
                raise CommandError("Enter one valid recipient address.") from None
        if options["gmail"]:
            address = settings.EMAIL_HOST_USER or input("Gmail address: ").strip()
            try:
                validate_email(address)
            except ValidationError:
                raise CommandError("Enter a single valid Gmail address.") from None
            with warnings.catch_warnings():
                warnings.simplefilter("error", GetPassWarning)
                try:
                    password = settings.EMAIL_HOST_PASSWORD or getpass("Google app password: ")
                except (GetPassWarning, EOFError):
                    raise CommandError("Use a terminal with hidden password input.") from None
            password = "".join(password.split())
            if len(password) != 16 or not password.isascii():
                raise CommandError("Use the 16-character Google app password.")
            port = options["port"] or settings.EMAIL_PORT
            backend = GmailBackend(
                username=address, password=password, port=port,
                use_ssl=port == 465, use_tls=port == 587,
            )
        else:
            if options["port"]:
                raise CommandError("--port requires --gmail.")
            address = "demo@example.invalid"
            backend = LocalOutbox()

        message = EmailMessage(
            subject=render_to_string("email/demo_subject.txt").strip(),
            body=render_to_string("email/demo_body.txt"),
            from_email=address,
            to=[recipient or address],
            connection=backend,
        )
        if options["gmail"]:
            stage = None
            try:
                with backend:
                    stage = "message submission"
                    if message.send() != 1:
                        raise CommandError("Gmail did not accept the test message.")
                    stage = "disconnect"
            except OSError as error:
                # US-112 — Once SMTP accepts a message, a failed disconnect should not prompt a
                # duplicate send.
                if stage == "disconnect":
                    self.stderr.write("Gmail accepted the message but disconnect failed.")
                else:
                    raise CommandError(gmail_error(error, stage or backend.stage, port)) from None
            self.stdout.write("Gmail accepted the test message. Check the recipient's inbox and spam.")
        else:
            try:
                if message.send() != 1:
                    raise CommandError("No local preview was written.")
            except OSError as error:
                raise CommandError(f"Local outbox write failed ({type(error).__name__}).") from None
            self.stdout.write(f"Local preview only: {backend.last_path}")
