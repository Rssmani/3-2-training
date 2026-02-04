import requests
import os
from dotenv import load_dotenv
from flask import Flask, render_template, request
import mysql.connector 
from flask_mysqldb import MySQL
load_dotenv()

API_KEY = os.getenv("NINJA_API_KEY")

con = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_DATABASE")
)
print("✅ Database connected successfully")
cursor = con.cursor()
if not API_KEY:
    raise ValueError("API key not found. Check your .env file.")

API_URL = "https://api.api-ninjas.com/v1/quotes"

headers = {
    "X-Api-Key": API_KEY
}

app = Flask(__name__)

def generate_ai_quote():
    response = requests.get(API_URL, headers=headers)
    data = response.json()

    if isinstance(data, list) and len(data) > 0:
        quote = data[0]["quote"]
        author = data[0]["author"]
        return quote, author
    else:
        return "No quote received", "Unknown"

@app.route("/")
def index():
    quote, author = generate_ai_quote()
    return render_template(
        "index.html",
        quote1=quote,
        author1=author
    )

@app.route("/")
def home():
    return render_template('home.html')

@app.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']


        cursor.execute("insert into login (username,password) VALUES (%s,%s)", (username, password))
        con.commit()
        return "Values Saved!"
    return render_template('login.html')

@app.route("/registration", methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        email = request.form['email']


        cursor.execute("INSERT INTO registration (username,emial,password) VALUES (%s, %s, %s)", (username,email,password))
        con.commit()

        return "Values Saved!"
    return render_template('registration.html')

if __name__ == "__main__":
    app.run(debug=True)