import telebot, smtplib, random, time, re, html
from email.mime.text import MIMEText

xT = "8908556557:AAECC2m142m2mlphfSa23MwaPbKnWBacaLY"
xG = "user@gmail.com"
xP = "oass"
#get pass from : https://myaccount.google.com/apppasswords
BoT = telebot.TeleBot(xT, parse_mode="HTML")

xSeSs = {}
xCoOl = {}
xOtP = 300
xMaXAtTs = 3


def SeNdEmAiL(eMail, cOde):
    bOdy = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>xMaSrY Verification</title>
</head>
<body style="margin:0;padding:0;background:#090909;font-family:Arial,sans-serif;color:#fff;">
<table width="100%" cellpadding="0" cellspacing="0" style="background:#090909;padding:40px 15px;">
<tr><td align="center">
<table width="100%" cellpadding="0" cellspacing="0" style="max-width:480px;background:#111;border:1px solid #292929;border-radius:14px;overflow:hidden;">
<tr><td style="height:4px;background:#e32636;"></td></tr>
<tr><td align="center" style="padding:35px 25px 20px;">
<h1 style="margin:0;font-size:27px;letter-spacing:2px;color:#fff;">xMaSrY<span style="color:#e32636;">_BoT</span></h1>
<p style="margin:10px 0 0;color:#777;font-size:11px;letter-spacing:3px;">SECURE VERIFICATION SYSTEM</p>
</td></tr>
<tr><td style="padding:15px 30px;text-align:center;">
<h2 style="font-size:21px;color:#fff;margin:0 0 12px;">Email Verification</h2>
<p style="font-size:14px;line-height:1.8;color:#999;margin:0;">We received a request to verify your email address. Use the verification code below to continue.</p>
</td></tr>
<tr><td align="center" style="padding:25px 20px;">
<div style="background:#1a1a1a;border:1px solid #383838;border-radius:10px;padding:22px 15px;">
<p style="margin:0 0 12px;color:#888;font-size:11px;letter-spacing:2px;">YOUR VERIFICATION CODE</p>
<div style="font-size:34px;font-weight:bold;letter-spacing:9px;color:#e32636;">{cOde}</div>
</div>
</td></tr>
<tr><td align="center" style="padding:0 25px 25px;">
<p style="font-size:13px;color:#aaa;margin:0;">This code expires in <b style="color:#fff;">5 minutes.</b></p>
<p style="font-size:12px;color:#777;line-height:1.7;margin-top:15px;">If you didn't request this code, you can safely ignore this email. Never share your verification code with anyone.</p>
</td></tr>
<tr><td style="border-top:1px solid #292929;padding:22px;text-align:center;">
<p style="margin:0;color:#777;font-size:11px;">POWERED BY <b style="color:#e32636;">xMaSrY_BoT</b></p>
<p style="margin:8px 0 0;color:#555;font-size:10px;">© 2026 MASRY. ALL RIGHTS RESERVED.</p>
</td></tr>
</table>
</td></tr>
</table>
</body>
</html>"""
    mSg = MIMEText(bOdy, "html", "utf-8")
    mSg["Subject"] = "Email Verification - xMaSrY"
    mSg["From"] = xG
    mSg["To"] = eMail
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=20) as server:
        server.login(xG, xP)
        server.send_message(mSg)


def IsCanCel(message):
    return (message.text or "").strip().lower() == "/cancel"


@BoT.message_handler(commands=["start"])
def StaRt(message):
    xSeSs.pop(message.from_user.id, None)
    NaMe = html.escape(message.from_user.first_name or "User")
    BoT.reply_to(message, f'<tg-emoji emoji-id="5303239451743396488">✅</tg-emoji><b> Hi {NaMe} WELCOME! </b><b><tg-emoji emoji-id="5319227080955672287">😏</tg-emoji></b>\n\n<b><tg-emoji emoji-id="5967280668885913944">✉️</tg-emoji></b><b> SEND YOUR EMAIL ADDRESS TO RECEIVE A VERIFICATION CODE </b><b><tg-emoji emoji-id="5985817223749439505">✉️</tg-emoji></b>')
    BoT.register_next_step_handler(message, GetEmAiL)


def GetEmAiL(message):
    if IsCanCel(message):
        xSeSs.pop(message.from_user.id, None)
        BoT.reply_to(message, "Verification cancelled.")
        return
    eMail = (message.text or "").strip().lower()
    if not re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", eMail):
        BoT.reply_to(message, "Invalid email address. Try again.")
        BoT.register_next_step_handler(message, GetEmAiL)
        return
    uId = message.from_user.id
    nOw = time.time()
    if nOw - xCoOl.get(uId, 0) < 60:
        ReMaiNing = int(60 - (nOw - xCoOl[uId]))
        BoT.reply_to(message, f'<b>PLEASE WAIT {ReMaiNing} SECONDS BEFORE REQUESTING ANOTHER CODE</b> <tg-emoji emoji-id="5472267631979405211">🚫</tg-emoji>')
        return
    cOde = str(random.SystemRandom().randint(100000, 999999))
    try:
        SeNdEmAiL(eMail, cOde)
        xSeSs[uId] = {"email": eMail, "code": cOde, "expires": nOw + xOtP, "attempts": 0}
        xCoOl[uId] = nOw
        BoT.reply_to(message, '<b>VERIFICATION CODE SENT SUCCESSFULLY!</b> <tg-emoji emoji-id="5303239451743396488">✅</tg-emoji>\n\n<b><tg-emoji emoji-id="5967280668885913944">✉️</tg-emoji></b><b> ENTER THE 6-DIGIT CODE YOU RECEIVED </b><b><tg-emoji emoji-id="6032693626394382504">👤</tg-emoji></b>\n<b>EXPIRES IN 5 MINUTES!</b> <tg-emoji emoji-id="5336965905773504919">🗣</tg-emoji>')
        BoT.register_next_step_handler(message, VeRiFyCode)
    except Exception as e:
        print("EMAIL ERROR:", e)
        BoT.reply_to(message, '<b><tg-emoji emoji-id="5472267631979405211">🚫</tg-emoji> FAILED TO SEND EMAIL, PLEASE TRY AGAIN LATER </b><tg-emoji emoji-id="5208726561796146418">💐</tg-emoji>')


def VeRiFyCode(message):
    uId = message.from_user.id
    if IsCanCel(message):
        xSeSs.pop(uId, None)
        BoT.reply_to(message, "Verification cancelled.")
        return
    dAta = xSeSs.get(uId)
    if not dAta:
        BoT.reply_to(message, "<b><tg-emoji emoji-id='5260342697075416641'>❌</tg-emoji> SESSION EXPIRED, START A NEW ONE</b>")
        return
    if time.time() > dAta["expires"]:
        xSeSs.pop(uId, None)
        BoT.reply_to(message, "<b><tg-emoji emoji-id='5472267631979405211'>🚫</tg-emoji> CODE EXPIRED</b>")
        return
    EnTeRed = (message.text or "").strip()
    if EnTeRed == dAta["code"]:
        eMail = html.escape(dAta["email"])
        xSeSs.pop(uId, None)
        BoT.reply_to(message, '<b>EMAIL VERIFIED SUCCESSFULLY!</b> <tg-emoji emoji-id="5303239451743396488">✅</tg-emoji>\n\n<b><tg-emoji emoji-id="5967280668885913944">✉️</tg-emoji> EMAIL :</b> ' + eMail)
        return
    dAta["attempts"] += 1
    ReMaiNing = xMaXAtTs - dAta["attempts"]
    if ReMaiNing <= 0:
        xSeSs.pop(uId, None)
        BoT.reply_to(message, "<b><tg-emoji emoji-id='5472267631979405211'>🚫</tg-emoji> TOO MANY INCORRECT ATTEMPTS</b>")
        return
    BoT.reply_to(message, f'<b><tg-emoji emoji-id="5472267631979405211">🚫</tg-emoji> INCORRECT CODE!</b>\n<b><tg-emoji emoji-id="5303091455760310940">🎲</tg-emoji> ATTEMPTS REMAINING : {ReMaiNing}</b>')
    BoT.register_next_step_handler(message, VeRiFyCode)


@BoT.message_handler(commands=["cancel"])
def CanCel(message):
    xSeSs.pop(message.from_user.id, None)
    BoT.reply_to(message, "Verification cancelled.")


print("xMaSrY_BoT IS RUNNING...")
BoT.infinity_polling(skip_pending=True)