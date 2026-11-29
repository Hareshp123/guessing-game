
from flask import Flask, render_template, request, redirect, url_for
import random

app = Flask(__name__)

def reset_game():
    global number, attempts, message
    number = random.randint(1, 30)
    attempts = 0
    message = "Guess a number between 1 and 30!"

reset_game()

@app.route("/", methods=["GET", "POST"])
def home():
    global number, attempts, message

    if request.method == "POST":
        try:
            guess = int(request.form["guess"])
            attempts += 1

            if guess > number:
                message = "Too High! Try Again 😎"
            elif guess < number:
                message = "Too Low! Try Again 😁"
            else:
                message = f"Congratulations! You Won! 🎉 Attempts: {attempts}"
        except (ValueError, KeyError):
            message = "Please enter a valid number!"

    return render_template(
        "index.html",
        message=message,
        attempts=attempts
    )

@app.route("/new")
def new_game():
    reset_game()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=False)
