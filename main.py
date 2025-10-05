from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email import encoders
import pandas as pd
import smtplib

df=pd.read_csv("Gmail/Recruter_email.csv")
print(df)
sender_email=""
app_pass=""

for index,row in df.iterrows():
    if row["condition"]==True:
        msg = MIMEMultipart()
        msg['From'] = sender_email
        receiver_email=row["Gmail"]
        msg['To'] = receiver_email
        subject="Exiceted in your company profile"
        body=(f"Hii {row['Name']},"
              f"<br>I am interested in your company profile as i am excited to know more about your company can we connect once<br><br><b>Thank you<br>8905525623<br>Divyank Jain Singhvi</b>")
        msg['Subject'] = subject
        msg.attach(MIMEText(body, "html"))



        filename = "Gmail/resume (2).pdf"
        with open(filename, "rb") as pdf_file:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(pdf_file.read())

        # Encode file to base64
        encoders.encode_base64(part)
        part.add_header(
            "Content-Disposition",
            f'attachment; filename="{filename}"',
        )
        msg.attach(part)

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(sender_email, app_pass)
            server.sendmail(sender_email, receiver_email, msg.as_string())

        print(f"Email sent successfully! to {row['Name']}")