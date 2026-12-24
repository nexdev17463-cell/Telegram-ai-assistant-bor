# Story Voice Assistant

A Telegram bot for reading user-supplied stories and playing audio in Telegram group voice chats.

## Current milestone

This repository is being built in small, testable stages. The initial commit establishes the project contract and CI checks. It is **not** yet a complete voice-chat player.

## Planned architecture

- **Bot API layer:** private-DM commands, uploads, admin authorization, and inline controls.
- **MTProto layer:** a separately authorized Telegram user session for voice-chat participation.
- **Voice-chat layer:** PyTgCalls for joining and streaming audio.
- **Content layer:** text, TXT, PDF, DOCX, and supported audio formats.
- **Speech layer:** Hindi TTS and an admin-managed voice profile, subject to model and hardware validation.
- **Playback layer:** chunked streaming, queue, pause/resume/skip/stop, and recovery.
- **Storage:** SQLite for settings and playback metadata.
- **CI:** GitHub Actions for syntax checks and automated tests.

## Important behavior and security

1. A Bot API token alone cannot join and speak in a Telegram group voice chat. The voice-chat client needs an authorized MTProto user session.
2. Keep `BOT_TOKEN`, `API_ID`, `API_HASH`, `SESSION_STRING`, and `ADMIN_ID` in GitHub Actions Secrets or the deployment environment. Never commit real credentials.
3. Voice cloning must only use a voice sample when its owner has explicitly consented.
4. The admin controls the single default cloned voice. Regular users cannot replace it.
5. Only supported, decodable file formats can be accepted; "every format" cannot be guaranteed.
6. GitHub Actions is for testing. A workflow runner is temporary and is not a permanent voice-chat host.

## Development

Use Python 3.12. Install the dependencies in `requirements.txt`, then run:

```bash
python -m app
```

The app will validate configuration before starting. Telegram and voice-chat integration will be added in subsequent milestones.

## Required environment variables

- `BOT_TOKEN`
- `API_ID`
- `API_HASH`
- `SESSION_STRING`
- `ADMIN_ID`

See `.env.example` for placeholders.
