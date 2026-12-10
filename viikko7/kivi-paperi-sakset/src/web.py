from secrets import token_bytes, token_urlsafe
from threading import Lock

from flask import Flask, abort, redirect, render_template, request, session, url_for

from web_game import DIFFERENTIAL_TO_FINISH, MODES, MOVES, WINS_TO_FINISH, WebGame


app = Flask(__name__)
app.config.update(SECRET_KEY=token_bytes(32), SESSION_COOKIE_SAMESITE="Lax")

games = {}
games_lock = Lock()


@app.get("/")
def index():
    if "browser_id" not in session:
        session["browser_id"] = token_urlsafe(16)
    with games_lock:
        game = games.get(session["browser_id"])
        return render_template(
            "game.html",
            game=game,
            modes=MODES,
            moves=MOVES,
            wins_to_finish=WINS_TO_FINISH,
            differential_to_finish=DIFFERENTIAL_TO_FINISH,
        )


@app.post("/start")
def start():
    mode = request.form.get("mode")
    if mode not in MODES:
        abort(400)

    browser_id = session.get("browser_id")
    if browser_id is not None:
        with games_lock:
            if browser_id not in games:
                games[browser_id] = WebGame(mode)
    return redirect(url_for("index"), code=303)


@app.post("/move")
def move():
    choice = request.form.get("move")
    if choice not in MOVES:
        abort(400)

    with games_lock:
        game = games.get(session.get("browser_id"))
        if game is not None and request.form.get("turn") == game.turn_token:
            game.play(choice)
    return redirect(url_for("index"), code=303)


@app.post("/reset")
def reset():
    browser_id = session.get("browser_id")
    with games_lock:
        game = games.get(browser_id)
        if game is not None and request.form.get("turn") == game.turn_token:
            del games[browser_id]
    return redirect(url_for("index"), code=303)


if __name__ == "__main__":
    app.run(port=5001)
