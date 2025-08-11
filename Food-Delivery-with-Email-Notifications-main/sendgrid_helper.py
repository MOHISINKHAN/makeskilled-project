import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SENDGRID_API_KEY = os.getenv('SENDGRID_API_KEY')

def send_email(to_email, subject, content):
    """
    Send email using SendGrid API
    """
    if not SENDGRID_API_KEY:
        logger.error("SENDGRID_API_KEY not found in environment variables")
        return None
    
    # Validate email addresses
    if not to_email or '@' not in to_email:
        logger.error(f"Invalid recipient email: {to_email}")
        return None
    
    # Use a verified sender email (this should be your verified domain/email)
    from_email = 'kaparevantumarreddy@gmail.com'  # Replace with your verified sender
    
    message = Mail(
        from_email=from_email,
        to_emails=to_email,
        subject=subject,
        html_content=content
    )
    
    try:
        sg = SendGridAPIClient(SENDGRID_API_KEY)
        response = sg.send(message)
        logger.info(f"Email sent successfully. Status code: {response.status_code}")
        return response.status_code
    except Exception as e:
        logger.error(f"Error sending email: {e}")
        # Log more details about the error
        if hasattr(e, 'body'):
            logger.error(f"Error body: {e.body}")
        if hasattr(e, 'headers'):
            logger.error(f"Error headers: {e.headers}")
        return None

def send_email_with_fallback(to_email, subject, content):
    """
    Send email with fallback to console logging if SendGrid fails
    """
    result = send_email(to_email, subject, content)
    
    if result is None:
        # Fallback: log the email content to console
        logger.info("Email sending failed. Logging email content:")
        logger.info(f"To: {to_email}")
        logger.info(f"Subject: {subject}")
        logger.info(f"Content: {content}")
        return False
    
    return True