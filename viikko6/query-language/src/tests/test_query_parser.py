import unittest

from player import Player
from query_parser import parse
from statistics import Statistics


class _PlayerReader:
    def __init__(self, players):
        self._players = players

    def get_players(self):
        return self._players


class QueryParserTest(unittest.TestCase):
    def setUp(self):
        self.nyr_17_goals = Player("NYR scorer", "NYR", 17, 28)
        self.nyr_5_goals = Player("NYR assist", "NYR", 5, 10)
        self.phi_player = Player("PHI player", "PHI", 8, 12)
        self.edm_player = Player("EDM player", "EDM", 20, 35)

    def test_team_condition(self):
        matcher = parse("team = NYR")

        self.assertTrue(matcher.test(self.nyr_17_goals))
        self.assertFalse(matcher.test(self.phi_player))

    def test_numeric_conditions(self):
        self.assertTrue(parse("goals >= 17").test(self.nyr_17_goals))
        self.assertFalse(parse("goals >= 18").test(self.nyr_17_goals))
        self.assertTrue(parse("goals < 20").test(self.nyr_17_goals))
        self.assertFalse(parse("goals < 17").test(self.nyr_17_goals))

    def test_and_requires_all_conditions(self):
        matcher = parse("team = NYR and goals >= 10 and goals < 20")

        self.assertTrue(matcher.test(self.nyr_17_goals))
        self.assertFalse(matcher.test(self.nyr_5_goals))
        self.assertFalse(matcher.test(self.edm_player))

    def test_or_and_precedence(self):
        matcher = parse(
            "team = PHI and assists >= 10 and goals < 10 "
            "or team = EDM and points >= 50"
        )

        self.assertTrue(matcher.test(self.phi_player))
        self.assertTrue(matcher.test(self.edm_player))
        self.assertFalse(matcher.test(self.nyr_17_goals))

    def test_parser_matcher_works_with_statistics_matches(self):
        stats = Statistics(_PlayerReader([
            self.nyr_17_goals,
            self.nyr_5_goals,
            self.phi_player,
            self.edm_player,
        ]))

        matched_players = stats.matches(
            parse("team = NYR and goals >= 10 and goals < 20")
        )

        self.assertEqual(matched_players, [self.nyr_17_goals])

    def test_not_condition(self):
        matcher = parse("not team = NYR")

        self.assertFalse(matcher.test(self.nyr_17_goals))
        self.assertTrue(matcher.test(self.phi_player))

    def test_not_binds_more_tightly_than_and_and_or(self):
        matcher = parse(
            "not team = NYR and assists >= 10 or team = EDM"
        )

        self.assertFalse(matcher.test(self.nyr_17_goals))
        self.assertTrue(matcher.test(self.phi_player))
        self.assertTrue(matcher.test(self.edm_player))

    def test_rejects_invalid_queries(self):
        for query in (
            "",
            "not",
            "team =",
            "goals > 10",
            "goals >= ten",
            "team = NYR and",
            "team = NYR or or team = EDM",
        ):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)


if __name__ == "__main__":
    unittest.main()
