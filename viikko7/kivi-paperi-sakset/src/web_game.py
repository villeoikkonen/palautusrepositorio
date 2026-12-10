from secrets import token_urlsafe

from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu
from tuomari import Tuomari


MODES = {
    "a": "Ihmistä vastaan",
    "b": "Tekoälyä vastaan",
    "c": "Parannettua tekoälyä vastaan",
}

MOVES = {"k": "Kivi", "p": "Paperi", "s": "Sakset"}


class WebGame:
    def __init__(self, mode):
        self.mode = mode
        self.score = Tuomari()
        self.pending_move = None
        self.last_round = None
        self.turn_token = token_urlsafe(16)
        self.ai = None
        if mode == "b":
            self.ai = Tekoaly()
        elif mode == "c":
            self.ai = TekoalyParannettu(10)

    def play(self, move):
        self.turn_token = token_urlsafe(16)
        if self.ai is None:
            if self.pending_move is None:
                self.pending_move = move
                return

            first_move, second_move = self.pending_move, move
            self.pending_move = None
        else:
            first_move, second_move = move, self.ai.anna_siirto()
            # The CLI picks the AI move before remembering the current move,
            # and does not remember the opening move.
            if self.mode == "c" and self.last_round is not None:
                self.ai.aseta_siirto(move)

        first_score = self.score.ekan_pisteet
        second_score = self.score.tokan_pisteet
        self.score.kirjaa_siirto(first_move, second_move)

        winner = None
        if self.score.ekan_pisteet > first_score:
            winner = 1
        elif self.score.tokan_pisteet > second_score:
            winner = 2
        self.last_round = (first_move, second_move, winner)
