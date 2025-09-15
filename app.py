from flask import Flask, render_template, request, redirect, url_for
import random
import sqlite3

def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS scores
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT NOT NULL UNIQUE,
                  score INTEGER NOT NULL)''')
    conn.commit()
    conn.close()

init_db()

app = Flask(__name__)
app.secret_key = 'supersecretkey123!@#'


questions = [
    {
        "id": 1,
        "question": "Which company developed the PlayStation console?",
        "options": ["Microsoft", "Sony", "Nintendo", "Sega"],
        "answer": "Sony"
    },
    {
        "id": 2,
        "question": "What is the best-selling video game of all time?",
        "options": ["Minecraft", "Tetris", "Grand Theft Auto V", "Wii Sports"],
        "answer": "Minecraft"
    },
    {
        "id": 3,
        "question": "Which console was released first: Xbox or PlayStation?",
        "options": ["Xbox", "PlayStation"],
        "answer": "PlayStation"
    },
    {
        "id": 4,
        "question": "What is the name of the main character in 'The Legend of Zelda' series?",
        "options": ["Zelda", "Link", "Ganon", "Mario"],
        "answer": "Link"
    },
    {
        "id": 5,
        "question": "Which game features a character named 'Master Chief'?",
        "options": ["Call of Duty", "Halo", "Destiny", "Doom"],
        "answer": "Halo"
    },
    {
        "id": 6,
        "question": "What year was the first Super Mario game released?",
        "options": ["1983", "1985", "1990", "1995"],
        "answer": "1985"
    },
    {
        "id": 7,
        "question": "Which console is known for its motion controls and the game 'Wii Sports'?",
        "options": ["Xbox 360", "PlayStation 3", "Nintendo Wii", "Sega Dreamcast"],
        "answer": "Nintendo Wii"
    },
    {
        "id": 8,
        "question": "What is the name of the princess in the 'Super Mario' series?",
        "options": ["Zelda", "Peach", "Daisy", "Rosalina"],
        "answer": "Peach"
    },
    {
        "id": 9,
        "question": "Which game is set in the fictional city of Los Santos?",
        "options": ["Grand Theft Auto V", "Watch Dogs", "Cyberpunk 2077", "Red Dead Redemption"],
        "answer": "Grand Theft Auto V"
    },
    {
        "id": 10,
        "question": "What is the name of the protagonist in 'The Witcher' series?",
        "options": ["Geralt of Rivia", "Ciri", "Yennefer", "Triss"],
        "answer": "Geralt of Rivia"
    },
    {
        "id": 11,
        "question": "Which game features a battle royale mode called 'Warzone'?",
        "options": ["Fortnite", "Apex Legends", "Call of Duty", "PUBG"],
        "answer": "Call of Duty"
    },
    {
        "id": 12,
        "question": "What is the name of the handheld console released by Nintendo in 2017?",
        "options": ["Nintendo Switch", "Nintendo 3DS", "Game Boy Advance", "PlayStation Vita"],
        "answer": "Nintendo Switch"
    },
    {
        "id": 13,
        "question": "Which game is known for its building mechanics and blocky graphics?",
        "options": ["Roblox", "Fortnite", "Minecraft", "Terraria"],
        "answer": "Minecraft"
    },
    {
        "id": 14,
        "question": "What is the name of the protagonist in 'Red Dead Redemption 2'?",
        "options": ["John Marston", "Arthur Morgan", "Dutch van der Linde", "Micah Bell"],
        "answer": "Arthur Morgan"
    },
    {
        "id": 15,
        "question": "Which game features a character named 'Kratos'?",
        "options": ["God of War", "Assassin's Creed", "Dark Souls", "The Last of Us"],
        "answer": "God of War"
    },
    {
        "id": 16,
        "question": "What is the name of the virtual reality headset developed by Oculus?",
        "options": ["Oculus Rift", "HTC Vive", "PlayStation VR", "Valve Index"],
        "answer": "Oculus Rift"
    },
    {
        "id": 17,
        "question": "Which game is set in the post-apocalyptic world of the Commonwealth?",
        "options": ["Fallout 4", "The Last of Us", "Metro Exodus", "Horizon Zero Dawn"],
        "answer": "Fallout 4"
    },
    {
        "id": 18,
        "question": "What is the name of the protagonist in 'Assassin's Creed Valhalla'?",
        "options": ["Eivor", "Kassandra", "Altair", "Edward Kenway"],
        "answer": "Eivor"
    },
    {
        "id": 19,
        "question": "Which game features a character named 'Lara Croft'?",
        "options": ["Uncharted", "Tomb Raider", "Resident Evil", "The Last of Us"],
        "answer": "Tomb Raider"
    },
    {
        "id": 20,
        "question": "What is the name of the fictional sport in 'Rocket League'?",
        "options": ["Soccer", "Rocket Ball", "Car Ball", "Supersonic Acrobatic Rocket-Powered Battle-Cars"],
        "answer": "Soccer"
    },
    {
        "id": 21,
        "question": "Which game is known for its battle royale mode and building mechanics?",
        "options": ["Fortnite", "Apex Legends", "PUBG", "Call of Duty: Warzone"],
        "answer": "Fortnite"
    },
    {
        "id": 22,
        "question": "What is the name of the protagonist in 'The Last of Us'?",
        "options": ["Joel", "Ellie", "Tommy", "Abby"],
        "answer": "Joel"
    },
    {
        "id": 23,
        "question": "Which game is set in the fictional world of Hyrule?",
        "options": ["The Witcher", "Dark Souls", "The Legend of Zelda", "Elden Ring"],
        "answer": "The Legend of Zelda"
    },
    {
        "id": 24,
        "question": "What is the name of the protagonist in 'Cyberpunk 2077'?",
        "options": ["V", "Johnny Silverhand", "Judy Alvarez", "Panam Palmer"],
        "answer": "V"
    },
    {
        "id": 25,
        "question": "Which game is known for its battle royale mode and shrinking play zone?",
        "options": ["Fortnite", "Apex Legends", "PUBG", "Call of Duty: Warzone"],
        "answer": "PUBG"
    },
    {
        "id": 26,
        "question": "What is the name of the protagonist in 'Horizon Zero Dawn'?",
        "options": ["Aloy", "Ellie", "Lara Croft", "Kassandra"],
        "answer": "Aloy"
    },
    {
        "id": 27,
        "question": "Which game features a character named 'Nathan Drake'?",
        "options": ["Tomb Raider", "Uncharted", "The Last of Us", "Red Dead Redemption"],
        "answer": "Uncharted"
    },
    {
        "id": 28,
        "question": "What is the name of the protagonist in 'Mass Effect'?",
        "options": ["Commander Shepard", "Garrus Vakarian", "Liara T'Soni", "Tali'Zorah"],
        "answer": "Commander Shepard"
    },
    {
        "id": 29,
        "question": "Which game is set in the fictional world of Azeroth?",
        "options": ["World of Warcraft", "The Elder Scrolls", "Dark Souls", "Final Fantasy"],
        "answer": "World of Warcraft"
    },
    {
        "id": 30,
        "question": "What is the name of the protagonist in 'Elden Ring'?",
        "options": ["The Tarnished", "Malenia", "Radahn", "Ranni"],
        "answer": "The Tarnished"
    }
]


@app.route('/')
def index():
    return render_template('index.html')

from flask import session

from flask import session

@app.route('/quiz', methods=['GET', 'POST'])
def quiz():

    name = session.get('name')
    print("Debug: Name from session:", name)

    if not name:
        return "Error: Name not provided. Please start the quiz again.", 400

    if request.method == 'POST':

        score = 0
        for q in questions:
            user_answer = request.form.get(str(q["id"]))
            if user_answer == q["answer"]:
                score += 1


        try:
            conn = sqlite3.connect('database.db')
            c = conn.cursor()
            c.execute('INSERT INTO scores (name, score) VALUES (?, ?)', (name, score))
            conn.commit()
        except sqlite3.Error as e:
            return f"Database error: {e}", 500
        finally:
            conn.close()

        return redirect(url_for('result', score=score))


    shuffled_questions = random.sample(questions, len(questions))
    for q in shuffled_questions:
        random.shuffle(q["options"])

    return render_template('quiz.html', questions=shuffled_questions)

@app.route('/result/<int:score>')
def result(score):
    total_questions = len(questions)


    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('SELECT name, score FROM scores ORDER BY score DESC LIMIT 10')
    leaderboard = c.fetchall()
    conn.close()


    ranked_leaderboard = list(enumerate(leaderboard, start=1))
    print("Debug: Leaderboard data:", ranked_leaderboard)
    return render_template('result.html', score=score, total_questions=total_questions, leaderboard=ranked_leaderboard)

@app.route('/name', methods=['GET', 'POST'])
def name():
    if request.method == 'POST':
        name = request.form['name']

        # Check if the name already exists in the database
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute('SELECT name FROM scores WHERE name = ?', (name,))
        existing_name = c.fetchone()
        conn.close()

        if existing_name:
            # If the name exists, show an error message
            return render_template('name.html', error="This username already exists")

        # If the name is unique, store it in the session and redirect to the quiz
        session['name'] = name
        return redirect(url_for('quiz'))

    return render_template('name.html')


if __name__ == '__main__':
    app.run(debug=True)


