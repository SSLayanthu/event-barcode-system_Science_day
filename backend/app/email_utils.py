from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Attachment, FileContent, FileName, FileType, Disposition
import base64
from .config import SENDGRID_API_KEY, EMAIL_FROM

def send_registration_email(to_email: str, applicant_name: str, session_title: str, barcode_path: str, feedback_qr_path: str):
    # Simple SendGrid example - in production use templates and better error handling.
    if not SENDGRID_API_KEY:
        print('SENDGRID_API_KEY not set, skipping email send.')
        return False
    message = Mail(
        from_email=EMAIL_FROM,
        to_emails=to_email,
        subject=f"Registration confirmed — {session_title}",
        html_content=f"<p>Hello {applicant_name},</p><p>Your registration for {session_title} is confirmed.</p>"                             f"<p>Please present the barcode at check-in.</p>"
    )
    # attach barcode image if exists
    try:
        with open(barcode_path, 'rb') as f:
            data = f.read()
        encoded = base64.b64encode(data).decode()
        attachedFile = Attachment(
            FileContent(encoded),
            FileName('barcode.png'),
            FileType('image/png'),
            Disposition('attachment')
        )
        message.attachment = attachedFile
        sg = SendGridAPIClient(SENDGRID_API_KEY)
        resp = sg.send(message)
        print('Email sent', resp.status_code)
        return True
    except Exception as e:
        print('Email send failed', e)
        return False
