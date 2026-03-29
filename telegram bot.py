import os

from telebot import TeleBot
from telebot.apihelper import delete_message
from telebot.types import ReplyKeyboardMarkup, KeyboardButton, Message
import  sqlite3
from datetime import datetime
from dotenv import load_dotenv


load_dotenv()

TELEGRAM_BOT = os.getenv('TELEGRAM_API')


class Database:
    def __init__(self) -> None:
        self.connection = sqlite3.connect("notes.db", check_same_thread=False)
        self.cursor = self.connection.cursor()
        self.cursor.execute(
            "CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, text TEXT)")

    def add_note(self, user_id: int, text: str) -> None:
        self.cursor.execute("INSERT INTO notes(user_id, text) VALUES (?,?)", (user_id, text))
        self.connection.commit()

    def get_notes(self, user_id: int) -> list[dict]:
        self.cursor.execute("SELECT * FROM notes WHERE user_id = ?", (user_id,))
        return self.cursor.fetchall()

    def delete_note(self, user_id: int, note_id: int) -> None:
        self.cursor.execute("DELETE FROM notes WHERE  user_id = ? AND id = ?", (user_id, note_id))
        self.connection.commit()


db = Database()
bot = TeleBot(TELEGRAM_BOT)

@bot.message_handler(commands=["start"])
def send_welcome(message):
    markup = ReplyKeyboardMarkup(row_width=3)
    markup.add(KeyboardButton("Add note"))
    markup.add(KeyboardButton("Check notes"))
    markup.add(KeyboardButton("Delete note"))
    bot.send_message(message.chat.id, "Choose what do you like to do ", reply_markup=markup)

@bot.message_handler(commands=["help"])
def send_help(message):
    bot.send_message(message.chat.id, "If you have some troubles pls connact @dkls")

@bot.message_handler(func=lambda message: message.text == "Add note")
def add_note(message):
    bot.send_message(message.chat.id, "Write your note here")
    bot.register_next_step_handler(message, save_note)

def save_note(message):
    db.add_note(user_id =message.from_user.id, text = message.text)
    bot.send_message(message.chat.id, "Your note has been added")

@bot.message_handler(func=lambda message: message.text == "Check notes")
def check_notes(message):
    checked_message =  db.get_notes(user_id = message.from_user.id)
    for checked in checked_message:
        bot.send_message(message.chat.id, f"{checked[0]}-{checked[2]}")


@bot.message_handler(func=lambda message: message.text == "Delete note")
def ask_to_delete_note(message):
    bot.send_message(message.chat.id, "Choose what note do you want to delete")
    bot.register_next_step_handler(message, delete_note_handler)

def delete_note_handler(message):
    note_id = int(message.text)
    db.delete_note(user_id =message.from_user.id, note_id = note_id )
    bot.send_message(message.chat.id, "Your note has been deleted")

bot.infinity_polling()