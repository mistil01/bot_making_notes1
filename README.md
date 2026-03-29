# Notes Bot 🤖

A Telegram bot for managing personal notes with SQLite database storage.

## Features

- Add personal notes
- View all your notes with IDs
- Delete notes by ID
- Each user sees only their own notes

## Tech Stack

- Python 3.13
- [pyTelegramBotAPI](https://github.com/eternnoir/pyTelegramBotAPI)
- SQLite3 (built-in)
- python-dotenv

## Setup

1. Clone the repository:
```
git clone https://github.com/yourusername/notes-bot.git
cd notes-bot
```

2. Install dependencies:
```
pip install -r requirements.txt
```

3. Create a `.env` file in the root directory:
```
TELEGRAM_API=your_telegram_bot_token
```

4. Run the bot:
```
python "telegram bot.py"
```

## Usage

1. Start the bot with `/start`
2. Choose an action from the keyboard:
   - **Add note** — write and save a new note
   - **Check notes** — view all your notes with IDs
   - **Delete note** — delete a note by its ID
3. Use `/help` if you have any issues

## Project Structure

```
├── telegram bot.py    # Main bot file
├── notes.db           # SQLite database (auto-created)
├── requirements.txt   # Dependencies
├── .env               # Secret tokens (not in git)
└── .gitignore
```

## Database Schema

```sql
CREATE TABLE notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    text TEXT
)
```
