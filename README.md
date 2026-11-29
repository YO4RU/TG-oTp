<div align="center">

  <img src="https://capsule-render.vercel.app/api?type=venom&height=220&color=0:090909,50:30070d,100:e32636&text=xMaSrY_BoT&fontColor=ffffff&fontSize=58&fontAlignY=45&desc=SECURE%20EMAIL%20VERIFICATION%20SYSTEM&descAlignY=68&descSize=14&stroke=e32636&strokeWidth=1" width="100%" alt="xMaSrY_BoT banner">

  <br>

  <img src="https://img.shields.io/badge/PYTHON-111111?style=for-the-badge&logo=python&logoColor=e32636">
  <img src="https://img.shields.io/badge/TELEGRAM-111111?style=for-the-badge&logo=telegram&logoColor=e32636">
  <img src="https://img.shields.io/badge/GMAIL_SMTP-111111?style=for-the-badge&logo=gmail&logoColor=e32636">

  <br><br>

   **A clean and secure email verification bot built for Telegram.**

  <br>

  [FEATURES](#-features) · [INSTALLATION](#-installation) · [CONFIGURATION](#-configuration) · [COMMANDS](#-commands) · [SECURITY](#-security)

</div>

---

##  01 · OVERVIEW

`xMaSrY_BoT` allows Telegram users to verify ownership of an email address using a one-time six-digit code delivered through Gmail.

The project combines a minimal Telegram interaction flow with a custom HTML email template matching the xMaSrY visual identity.

##  02 · FEATURES

<table>
  <tr>
    <td width="50%">
      <h3>✉ Email Delivery</h3>
      Sends verification codes through Gmail SMTP over a secure SSL connection.
    </td>
    <td width="50%">
      <h3>⌛ Code Expiration</h3>
      Verification codes automatically expire after five minutes.
    </td>
  </tr>
  <tr>
    <td>
      <h3> Attempt Protection</h3>
      Limits each verification session to three incorrect attempts.
    </td>
    <td>
      <h3>⏱ Request Cooldown</h3>
      Applies a 60-second cooldown between code requests.
    </td>
  </tr>
  <tr>
    <td>
      <h3>🎨 Custom Email Design</h3>
      Includes a responsive HTML email template with the xMaSrY identity.
    </td>
    <td>
      <h3> Simple Controls</h3>
      Start or cancel verification directly inside Telegram.
    </td>
  </tr>
</table>

##  03 · HOW IT WORKS

```text
       TELEGRAM USER
             │
             ▼
        /start command
             │
             ▼
       Enter email address
             │
             ▼
       Validate email format
             │
             ▼
      Generate 6-digit code
             │
             ▼
        Send with Gmail
             │
             ▼
      User enters the code
             │
       ┌─────┴─────┐
       ▼           ▼
    SUCCESS      FAILED
       │           │
       ▼           ▼
 Email verified  Retry / Lock
```

##  04 · INSTALLATION

1. Clone the repository

```bash
git clone https://github.com/USERNAME/REPOSITORY.git
cd REPOSITORY
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Configure your credentials

Set your Telegram bot token, Gmail address, and Gmail App Password in your local configuration.

4. Start the bot

```bash
python bot.py
```

##  05 · CONFIGURATION

| Setting | Description |
|:--|:--|
| `xT` | Telegram bot token |
| `xG` | Gmail sender address |
| `xP` | Gmail App Password |
| `xOtP` | Verification lifetime — 300 seconds |
| `xMaXAtTs` | Maximum incorrect attempts — 3 |

### Gmail App Password

1. Enable 2-Step Verification on your Google Account.
2. Visit [Google App Passwords](https://myaccount.google.com/apppasswords).
3. Generate an App Password.
4. Configure it locally as `xP`.

> Important: Never publish your Telegram token or Gmail App Password. Use environment variables or a private local configuration file, and keep credentials out of Git commits. If credentials have already been exposed, revoke and replace them.

##  06 · COMMANDS

| Command | Action |
|:--|:--|
| `/start` | Start the email verification process |
| `/cancel` | Cancel the current verification session |

##  07 · PROJECT STRUCTURE

```text
xMaSrY_BoT/
│
├── bot.py
├── requirements.txt
└── README.md
```

##  08 · TECH STACK

- Python — Core programming language.
- pyTelegramBotAPI — Telegram Bot API integration.
- smtplib — Gmail SMTP email delivery.
- MIMEText — HTML email composition.

##  09 · SECURITY

- Verification codes are generated using Python's `SystemRandom`.
- Codes expire after five minutes.
- Each session allows a maximum of three incorrect attempts.
- A per-user cooldown helps reduce repeated email requests.
- Session data is stored in memory and is cleared when the process restarts.
- Only verify email addresses whose owners have requested verification.

---

<div align="center">

  <img src="https://capsule-render.vercel.app/api?type=rect&height=2&color=0:e32636,100:090909" width="100%">

  <h2> xMaSrY</h2>

   **DEVELOPED BY <a href="https://t.me/YO4RU">@YO4RU</a>**

  <sub> BUILT WITH PYTHON ·  POWERED BY xMaSrY_BoT</sub>

  <br><br>

  <img src="https://img.shields.io/badge/EGO_TEAM-111111?style=for-the-badge&labelColor=111111&color=e32636">

</div>
