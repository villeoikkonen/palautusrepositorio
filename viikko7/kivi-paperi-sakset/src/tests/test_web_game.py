import re
import subprocess
import sys
import unittest
from pathlib import Path

from web_game import WebGame


class WebGameTest(unittest.TestCase):
    def test_either_player_needs_three_wins_and_a_two_win_lead(self):
        for first, second, winner in (("k", "s", 1), ("s", "k", 2)):
            with self.subTest(winner=winner):
                game = WebGame("a")
                winning_round = (first, second)
                losing_round = (second, first)
                # The eventual winner leads 2–0, then 3–2. Neither score ends the match.
                for first_move, second_move in (
                    winning_round,
                    winning_round,
                    losing_round,
                    losing_round,
                    winning_round,
                    ("p", "p"),
                ):
                    game.play(first_move)
                    game.play(second_move)
                    self.assertIsNone(game.match_winner)
                self.assertEqual(game.score.tasapelit, 1)

                game.play(first)
                self.assertIsNone(game.match_winner)
                game.play(second)
                self.assertEqual(game.match_winner, winner)
                self.assertEqual(
                    (game.score.ekan_pisteet, game.score.tokan_pisteet),
                    (4, 2) if winner == 1 else (2, 4),
                )

                final_turn = game.turn_token
                game.play("p")
                self.assertEqual(game.turn_token, final_turn)
                self.assertIsNone(game.pending_move)
                self.assertEqual(game.last_round, (first, second, winner))

    def test_ai_modes_match_cli_moves_and_scores(self):
        # Keep the score close so both web games play the entire CLI sequence.
        moves = "pksksppsksskpssk"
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
