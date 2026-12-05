import os
import smtplib
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

def send_newsletter(html_content: str):
    sender = os.getenv("GMAIL_USER")
    password = os.getenv("GMAIL_APP_PASSWORD")
    receiver = os.getenv("RECEIVER_EMAIL")

    today_str = datetime.now().strftime("%Y년 %m월 %d일")
    
    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"⚾ [{today_str}] 오늘의 KBO 데일리 뉴스레터"
    msg["From"] = sender
    msg["To"] = receiver

    msg.attach(MIMEText(html_content, "html", "utf-8"))

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, receiver, msg.as_string())
    
    print(f"✅ 뉴스레터 발송 완료! ({receiver})")