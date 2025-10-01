import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(smtp_server, port, sender_email, sender_password, recipient_emails, subject, body):
    # Create a multipart message
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = ', '.join(recipient_emails)  # Join multiple email addresses with commas
    msg['Subject'] = subject
    
    # Add body to the email
    msg.attach(MIMEText(body, 'plain'))
    
    try:
        # Set up the server
        with smtplib.SMTP(smtp_server, port) as server:
            server.starttls()  # Secure the connection
            server.login(sender_email, sender_password)
            
            # Send the email to all recipients
            server.sendmail(sender_email, recipient_emails, msg.as_string())
        
        print(f"Email sent successfully to {', '.join(recipient_emails)}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # Example usage
    smtp_server = 'smtp.gmail.com'
    port = 587
    sender_email = 'monishadr27@gmail.com'
    sender_password = 'gfgj mybo vrtu zqcb'  # Use app-specific password for Gmail
    recipient_emails = input('Enter Email IDs separated by commas: ').split(',')
    subject = 'Hi'
    body = 'This is a test email sent from the command line using Python.'

    send_email(smtp_server, port, sender_email, sender_password, recipient_emails, subject, body)
    