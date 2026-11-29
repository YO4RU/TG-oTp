# xMaSrY_BoT

```{=html}
<p align="center">
```
`<b>`{=html}xMaSrY_BoT`</b>`{=html}`<br>`{=html} `<sub>`{=html}SECURE
EMAIL VERIFICATION SYSTEM`</sub>`{=html}
```{=html}
</p>
```
```{=html}
<p align="center">
```
`<img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white">`{=html}
`<img src="https://img.shields.io/badge/Telegram-Bot-26A5E4?style=flat-square&logo=telegram&logoColor=white">`{=html}
`<img src="https://img.shields.io/badge/Email-Gmail-EA4335?style=flat-square&logo=gmail&logoColor=white">`{=html}
`<img src="https://img.shields.io/badge/Status-Active-success?style=flat-square">`{=html}
```{=html}
</p>
```
A Telegram bot that sends a six-digit verification code to an email
address and verifies the code entered by the user.

## Features

-   Sends verification codes through Gmail SMTP.
-   HTML email template with the xMaSrY_BoT identity.
-   Six-digit randomly generated verification codes.
-   Code expiration after **5 minutes**.
-   Maximum of **3 incorrect attempts** per verification session.
-   **60-second** cooldown between code requests.
-   `/start` to begin a verification session.
-   `/cancel` to cancel the current session.
-   Basic email address validation.
-   HTML escaping for user-provided text displayed in Telegram.

## Requirements

-   Python 3.10 or newer.
-   A Telegram bot token from [@BotFather](https://t.me/BotFather).
-   A Gmail account with 2-Step Verification enabled.
-   A Gmail App Password.

## Installation

Clone the repository:

``` bash
git clone https://github.com/USERNAME/REPOSITORY.git
cd REPOSITORY
```

Install dependencies:

``` bash
pip install -r requirements.txt
```

## Configuration

Set these environment variables before running the bot:

  Variable               Description
  ---------------------- ------------------------------------------------
  `BOT_TOKEN`            Telegram bot token
  `GMAIL_ADDRESS`        Gmail address used to send verification emails
  `GMAIL_APP_PASSWORD`   Gmail App Password

Example for Linux or Pydroid terminal:

``` bash
export BOT_TOKEN="YOUR_TELEGRAM_BOT_TOKEN"
export GMAIL_ADDRESS="your-email@gmail.com"
export GMAIL_APP_PASSWORD="YOUR_GMAIL_APP_PASSWORD"
```

In your Python code, load the values with:

``` python
import os

xT = os.environ["BOT_TOKEN"]
xG = os.environ["GMAIL_ADDRESS"]
xP = os.environ["GMAIL_APP_PASSWORD"]
```

Do not put real credentials in your source code or commit them to
GitHub.

## Gmail App Password

1.  Enable 2-Step Verification on your Google Account.
2.  Open [Google App
    Passwords](https://myaccount.google.com/apppasswords).
3.  Generate an app password.
4.  Use that password as `GMAIL_APP_PASSWORD`.

Google may restrict App Password availability depending on account
security settings.

## Run

``` bash
python bot.py
```

When the bot starts, open it on Telegram and send `/start`.

## Commands

  Command     Description
  ----------- -----------------------------------------
  `/start`    Start email verification
  `/cancel`   Cancel the current verification session

## Verification Flow

1.  The user sends `/start`.
2.  The bot asks for an email address.
3.  The bot validates the email format.
4.  The bot sends a six-digit code to that address.
5.  The user enters the received code.
6.  The bot confirms the email when the code is correct.

A code expires after five minutes. The user has up to three incorrect
attempts.

## Project Structure

``` text
.
├── bot.py
├── README.md
└── requirements.txt
```

## Security Notes

-   Never publish your Telegram bot token or Gmail App Password.
-   If a credential has been exposed, revoke or rotate it immediately.
-   Keep secrets in environment variables, not in `bot.py`.
-   The current in-memory session and cooldown data are cleared when the
    bot restarts.
-   This project verifies access to an email inbox; it does not prove a
    person's real-world identity.
-   Use the bot only for addresses whose owners requested verification.

## Author

**xMaSrY**

Developer: [@YO4RU](https://t.me/YO4RU)

------------------------------------------------------------------------

```{=html}
<p align="center">
```
`<b>`{=html} xMaSrY_BoT `</b>`{=html}`<br>`{=html} `<sub>`{=html}BUILT
WITH PYTHON`</sub>`{=html}
```{=html}
</p>
```
