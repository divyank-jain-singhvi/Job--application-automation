from email.mime.text import MIMEText
import pandas as pd
import smtplib

df=pd.read_csv("Gmail/Recruter_email.csv")
print(df)
sender_email=""
app_pass=""

for index,row in df.iterrows():
    if row["condition"]==True:
        receiver_email=row["Gmail"]
        subject="Exiceted in your company profile"
        body=(f"Hii {row['Name']},"
              f"<br>I am interested in your company profile as i am excited to know more about your company can we connect once<br><br><b>Thank you<br>8905525623<br>Divyank Jain Singhvi</b>")
        msg=MIMEText(body,"html")
        msg['Subject']=subject
        msg['From']=sender_email
        msg['To']=receiver_email
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(sender_email, app_pass)
            server.sendmail(sender_email, receiver_email, msg.as_string())

        print(f"Email sent successfully! to {row['Name']}")