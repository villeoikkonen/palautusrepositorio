import unittest

from tekoaly_parannettu import TekoalyParannettu


class TekoalyParannettuTest(unittest.TestCase):
    def test_chooses_counter_to_most_common_following_move(self):
        cases = (
            ("kkk", "p"),
            ("kpk", "s"),
            ("kksksk", "k"),
        )

        for history, expected in cases:
            with self.subTest(history=history):
                ai = TekoalyParannettu(10)
                for move in history:
                    ai.aseta_siirto(move)

                self.assertEqual(ai.anna_siirto(), expected)

    def test_chooses_rock_when_most_common_following_move_is_tied(self):
        ai = TekoalyParannettu(10)
        for move in "kkpk":
            ai.aseta_siirto(move)

        self.assertEqual(ai.anna_siirto(), "k")


if __name__ == "__main__":
    unittest.main()
