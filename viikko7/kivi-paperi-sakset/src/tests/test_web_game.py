import re
import subprocess
import sys
import unittest
from pathlib import Path

from web_game import WebGame


class WebGameTest(unittest.TestCase):
    def test_ai_modes_match_cli_moves_and_scores(self):
        moves = "kppkskppssskpkpss"
        cli = Path(__file__).resolve().parents[1] / "index.py"

        for mode in ("b", "c"):
            with self.subTest(mode=mode):
                result = subprocess.run(
                    [sys.executable, str(cli)],
                    input="\n".join((mode, *moves, "x", "x", "")),
                    text=True,
                    capture_output=True,
                    check=True,
                )
                # The CLI picks one more AI move before noticing the exit move
                # and prints the final score again when the game ends.
                cli_moves = re.findall(r"Tietokone valitsi: ([kps])", result.stdout)
                cli_scores = re.findall(
                    r"Pelitilanne: (\d+) - (\d+)\nTasapelit: (\d+)", result.stdout
                )
                game = WebGame(mode)
                web_moves = []
                web_scores = []
                for move in moves:
                    game.play(move)
                    web_moves.append(game.last_round[1])
                    web_scores.append(
                        (game.score.ekan_pisteet, game.score.tokan_pisteet, game.score.tasapelit)
                    )

                self.assertEqual(web_moves, cli_moves[:-1])
                self.assertEqual(web_scores, [tuple(map(int, score)) for score in cli_scores[:-1]])
