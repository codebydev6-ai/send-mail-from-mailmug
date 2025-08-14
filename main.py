from fastapi import FastAPI
from fastapi.responses import HTMLResponse  
from pydantic import BaseModel
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


app = FastAPI()

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

# smtp config 
SMTP_SERVER = "smtp.mailmug.net"
SMTP_PROT = 2525
SMTP_LOGIN = "pumaaj8qvgxz2hyk"
SMTP_PASSWORD ="zcjhcu4prd0rrnty"
SENDER_EMAIL ="dev123@gmail.com"


#  REQUEST BODY FOR SENDING EMAIL   
class EmailRequest(BaseModel):  
    recipient :str
    name : str
    message : str



@app.get("/", response_class=HTMLResponse)
def home():
    return "<h1>Welcome to CodeByDev Email API</h1><p>Use /sending-email to send an email.</p>"


@app.post("/sending-email")
def sending_email(data :EmailRequest):

    with open ("static/style.css","r") as f:
        css_content = f.read()

    #  render html with jinja2 (pass css + dynamic values)
    template= templates.get_template("mail_temp.html")
    html_content= template.render(
        css= css_content,
        name = data.name,
        user_message= data.message,
       
    )

    # create email message
    message= MIMEMultipart('alternative')
    message["From"]= SENDER_EMAIL
    message["To"] =data.recipient
    message["Subject"]= f"Hello{data.name}, from codeByDev"
    message.attach(MIMEText(html_content,"html"))

    try:
        # connect & send email
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PROT)
        server.login(SMTP_LOGIN,SMTP_PASSWORD)
        server.sendmail(SENDER_EMAIL, data.recipient, message.as_string())
        server.quit()
        return{"status": "success", "message": f"Email send to {data.recipient}"}
    except Exception as e:
        return {"status" :"error", "message": str(e)}