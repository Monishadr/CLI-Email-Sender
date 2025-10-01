# import smtplib
# from email.mime.text import MIMEText
# from email.mime.multipart import MIMEMultipart

# def send_email(smtp_server, port, sender_email, sender_password, recipient_email, subject, body):
#     # Create a multipart message
#     msg = MIMEMultipart()
#     msg['From'] = sender_email
#     msg['To'] = recipient_email
#     msg['Subject'] = subject
    
#     # Add body to the email
#     msg.attach(MIMEText(body, 'plain'))
    
#     try:
#         # Set up the server
#         with smtplib.SMTP(smtp_server, port) as server:
#             server.starttls()  # Secure the connection
#             server.login(sender_email, sender_password)
            
#             # Send the email
#             server.sendmail(sender_email, recipient_email, msg.as_string())
        
#         print(f"Email sent successfully to {recipient_email}")
#     except Exception as e:
#         print(f"Error: {e}")

# if __name__ == "__main__":
#     # Example usage
#     smtp_server = 'smtp.gmail.com'
#     port = 587
#     sender_email = 'monishadr27@gmail.com'
#     sender_password = 'gfgj mybo vrtu zqcb'  # Use app-specific password for Gmail
#     recipient_email = input('Enter an Email ID: ')
#     subject = 'Hi'
#     body = 'This is a test email sent from the command line using Python.'
#     send_email(smtp_server, port, sender_email, sender_password, recipient_email, subject, body)



import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(smtp_server, port, sender_email, sender_password, recipient_email, subject, body):
    # Create a multipart message
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = recipient_email
    msg['Subject'] = subject
    
    # Add body to the email
    msg.attach(MIMEText(body, 'plain'))
    
    try:
        # Set up the server
        with smtplib.SMTP(smtp_server, port) as server:
            server.starttls()  # Secure the connection
            server.login(sender_email, sender_password)
            
            # Send the email
            server.sendmail(sender_email, recipient_email, msg.as_string())
        
        print(f"Email sent successfully to {recipient_email}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # Example usage
    smtp_server = 'smtp.gmail.com'
    port = 587
    sender_email = 'monishadr27@gmail.com'
    sender_password = 'gfgj mybo vrtu zqcb'  # Use app-specific password for Gmail
    recipient_email = input('Enter an Email ID: ')
    subject = input('Enter the subject of the email: ')
    body = input("Enter the body of the email: ")
    send_email(smtp_server, port, sender_email, sender_password, recipient_email, subject, body)
    

