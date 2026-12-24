# Story Voice Assistant

A professional Telegram story-reading bot developed in verifiable milestones.

## Implemented in this milestone

- Telegram Bot API polling runtime using python-telegram-bot.
- Premium inline dashboard with Player, Story Help, Settings, Status, and Commands sections.
- /start, /help, /id, /status, and /settings.
- Admin checks for voice-profile management commands.
- Honest "not enabled yet" responses for Voice Chat commands until the MTProto audio engine is wired.
- Environment validation and GitHub Actions compile/test workflow.

## Planned next milestones

1. Authorized Telethon user session and PyTgCalls lifecycle.
2. Voice Chat join/leave and audio playback controls.
3. Story ingestion: Telegram text, TXT, PDF, DOCX, and supported audio formats.
4. Chunked TTS, Hindi voice profile, and queue management.
5. Integration tests and deployment workflow.

## Requirements

- Python 3.12+
- Telegram Bot API token
- Telegram API ID and API hash from https://my.telegram.org
- Authorized Telegram user session string for Voice Chat participation
- Admin's numeric Telegram user ID

A Bot API token alone cannot join and speak in a group Voice Chat. The separate MTProto user session is required.

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
```

Fill .env with your own credentials, then start:

```bash
python -m app
```

On Windows, activate the virtual environment with .venv/Scripts/activate.

## GitHub Actions

The Python CI workflow runs on pushes, pull requests, and manual dispatch. It installs development dependencies, compiles the Python packages, and runs tests. CI does not need Telegram secrets because it does not connect to Telegram.

## Secrets and session safety

For a future runtime workflow, store credentials as GitHub Actions Secrets:

- BOT_TOKEN
- API_ID
- API_HASH
- SESSION_STRING
- ADMIN_ID

Never commit .env, session files, tokens, or real credentials. Never print session strings in logs. Use a voice sample only with the voice owner's explicit permission.

## Runtime limitations

GitHub Actions runners are temporary. They are useful for CI and short integration tests, not permanent Voice Chat hosting. Long-running deployment will be handled separately after the application is stable.
