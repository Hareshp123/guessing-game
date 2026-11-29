from flask import Flask, request, session, redirect, render_template_string
import random
import os

app = Flask(__name__)
app.secret_key = "guessing-game-secret"

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Guessing Game</title>
<style>
body {
    font-family: Arial;
    text-align: center;
    background: #e8f0fe;
    padding-top: 80px;
}
.box {
    background: white;
    padding: 30px;
    margin: auto;
    width: 320px;
    border-radius: 15px;
}
input, button {
    padding: 12px;
    margin: 8px;
}
button {
    background: blue;
    color: white;
    border: none;
    border-radius: 5px;
}
</style>
</head>
<body>
<div class="box">
<h1>🎯 Guessing Game</h1>
<p>Guess a number between 1 and 30</p>
<form method="POST">
<input type="number" name="guess" min="1" max="30" required>
<button type="submit">Guess</button>
</form>
<h3>{{ message }}</h3>
<p>Attempts: {{ attempts }}</p>
<a href="/new">New Game</a>
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if "number" not in session:
        session["number"] = random.randint(1, 30)
        session["attempts"] = 0

    message = "Enter your guess!"

    if request.method == "POST":
        guess = int(request.form["guess"])
        session["attempts"] += 1

        if guess == session["number"]:
            message = "🎉 Congratulations! You Won!"
        elif guess < session["number"]:
            message = "Too Low! Try Again."
        else:
            message = "Too High! Try Again."

    return render_template_string(
        HTML,
        message=message,
        attempts=session["attempts"]
    )

@app.route("/new")
def new_game():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
