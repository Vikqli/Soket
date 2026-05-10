import requests, random
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = "8551182581:AAGsLlu8qF-u3n-JR0QxJhGQN2FMzg9-5mg"
OMDB_API_KEY = "307ef68a"

def find_movie(name):
    try:
        data = requests.get(f"http://www.omdbapi.com/?t={name}&apikey={OMDB_API_KEY}", timeout=10).json()
        return data if data.get("Response") == "True" else None
    except:
        return None

async def start(update, context):
    await update.message.reply_text("Привет! Я бот, который поможет тебе найти фильмы на вечер:)\n/help - команды")

async def help(update, context):
    await update.message.reply_text("/movie Название\n/random\n/random2010\n/randomcomedy\n/randomaction")

async def movie(update, context):
    if not context.args:
        return await update.message.reply_text("Пример: /movie Матрица")
    name = " ".join(context.args)
    await update.message.reply_text(f"Ищу {name}...")
    if name.lower() == "матрица":
        name = "The Matrix"
    film = find_movie(name)
    if not film:
        return await update.message.reply_text("Не найден")
    text = f"*{film['Title']}* ({film['Year']})\nРейтинг: {film['imdbRating']}\n{film['Plot']}"
    await update.message.reply_photo(film['Poster'], caption=text, parse_mode="Markdown") if film['Poster'] != "N/A" else await update.message.reply_text(text, parse_mode="Markdown")

async def random_movie(update, context):
    await update.message.reply_text("Ищу...")
    data = requests.get(f"http://www.omdbapi.com/?s=movie&apikey={OMDB_API_KEY}", timeout=10).json()
    movies = data.get("Search", [])
    if movies:
        film = find_movie(random.choice(movies)['Title'])
        if film:
            text = f"*{film['Title']}* ({film['Year']})\nРейтинг: {film['imdbRating']}\n{film['Plot']}"
            await update.message.reply_photo(film['Poster'], caption=text, parse_mode="Markdown") if film['Poster'] != "N/A" else await update.message.reply_text(text, parse_mode="Markdown")

async def random_year(update, context):
    data = requests.get(f"http://www.omdbapi.com/?s=movie&y=2010&apikey={OMDB_API_KEY}", timeout=10).json()
    movies = data.get("Search", [])
    if movies:
        film = find_movie(random.choice(movies)['Title'])
        if film:
            text = f"*{film['Title']}* ({film['Year']})\nРейтинг: {film['imdbRating']}\n{film['Plot']}"
            await update.message.reply_photo(film['Poster'], caption=text, parse_mode="Markdown") if film['Poster'] != "N/A" else await update.message.reply_text(text, parse_mode="Markdown")

async def random_comedy(update, context):
    data = requests.get(f"http://www.omdbapi.com/?s=comedy&apikey={OMDB_API_KEY}", timeout=10).json()
    movies = data.get("Search", [])
    if movies:
        film = find_movie(random.choice(movies)['Title'])
        if film:
            text = f"*{film['Title']}* ({film['Year']})\nРейтинг: {film['imdbRating']}\n{film['Plot']}"
            await update.message.reply_photo(film['Poster'], caption=text, parse_mode="Markdown") if film['Poster'] != "N/A" else await update.message.reply_text(text, parse_mode="Markdown")

async def random_action(update, context):
    data = requests.get(f"http://www.omdbapi.com/?s=action&apikey={OMDB_API_KEY}", timeout=10).json()
    movies = data.get("Search", [])
    if movies:
        film = find_movie(random.choice(movies)['Title'])
        if film:
            text = f"*{film['Title']}* ({film['Year']})\nРейтинг: {film['imdbRating']}\n{film['Plot']}"
            await update.message.reply_photo(film['Poster'], caption=text, parse_mode="Markdown") if film['Poster'] != "N/A" else await update.message.reply_text(text, parse_mode="Markdown")

app = Application.builder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help))
app.add_handler(CommandHandler("movie", movie))
app.add_handler(CommandHandler("random", random_movie))
app.add_handler(CommandHandler("random2010", random_year))
app.add_handler(CommandHandler("randomcomedy", random_comedy))
app.add_handler(CommandHandler("randomaction", random_action))

print("Бот запущен!")
app.run_polling()