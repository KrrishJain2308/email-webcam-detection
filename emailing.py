import smtplib
from email.message import EmailMessage
import filetype

app_pass = "ccyg yhak hsek abou"
sender = "krrishjain2308@gmail.com"
receiver = "krrishjain2308@gmail.com"
def send_email(image_path):
    print("send_email started")
    email_message = EmailMessage()
    email_message["Subject"] = "We have a guest!"
    email_message.set_content("I just saw a guest!")

    with open(image_path,"rb") as file:
        content = file.read()
        kind = filetype.guess(content)
        if kind is None:
            raise ValueError("Cannot determine the image type.")
    email_message.add_attachment(content, maintype="image", subtype=kind.extension)

    gmail = smtplib.SMTP("smtp.gmail.com")
    gmail.ehlo()
    gmail.starttls()
    gmail.login(sender,app_pass)
    gmail.sendmail(sender,receiver,email_message.as_string())
    gmail.quit()
    print("send_email ended")



