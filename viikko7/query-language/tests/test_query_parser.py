import unittest

from player import Player
from query_parser import parse
from statistics import Statistics


class StubPlayerReader:
    def __init__(self, players):
        self._players = players

    def get_players(self):
        return self._players


class QueryParserTests(unittest.TestCase):
    def setUp(self):
        self.player = Player("Player", "BOS", 5, 2)

    def test_parses_team_condition(self):
        self.assertTrue(parse("team = BOS").test(self.player))
        self.assertFalse(parse("team = NYR").test(self.player))

    def test_parses_at_least_condition(self):
        self.assertTrue(parse("points >= 7").test(self.player))
        self.assertFalse(parse("goals >= 6").test(self.player))

    def test_parses_fewer_than_condition(self):
        self.assertTrue(parse("goals < 6").test(self.player))
        self.assertFalse(parse("goals < 5").test(self.player))

    def test_accepts_whitespace_around_tokens(self):
        self.assertTrue(parse("  goals \t >= \t 5  ").test(self.player))

    def test_parses_one_negation_prefix(self):
        self.assertFalse(parse("not team = BOS").test(self.player))
        self.assertTrue(parse("not goals >= 6").test(self.player))

    def test_parses_and_conditions(self):
        self.assertTrue(parse("team = BOS and goals >= 2").test(self.player))
        self.assertFalse(parse("team = NYR and goals >= 2").test(self.player))

    def test_parses_or_conditions(self):
        self.assertTrue(parse("team = NYR or goals >= 2").test(self.player))
        self.assertFalse(parse("team = NYR or goals >= 6").test(self.player))

    def test_and_has_higher_precedence_than_or(self):
        self.assertTrue(
            parse("team = BOS or team = NYR and goals >= 6").test(self.player)
        )

    def test_not_combines_with_and_and_or(self):
        self.assertFalse(
            parse("not team = BOS and goals >= 6").test(self.player)
        )
        self.assertTrue(
            parse("not team = NYR or goals >= 6").test(self.player)
        )

    def test_rejects_invalid_or_extra_syntax(self):
        invalid_queries = (
            "",
            "team =",
            "team == BOS",
            "goals <= 5",
            "goals >= 5.5",
            "goals >= 5 extra",
            "not not team = BOS",
            "1goals >= 5",
            "and team = BOS",
            "team = BOS and",
            "team = BOS or or team = NYR",
            "team = BOS and or goals >= 1",
            "team = BOS xor team = NYR",
        )
        for query in invalid_queries:
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)

    def test_rejects_parentheses(self):
        for query in ("(team = BOS)", "team = BOS and (goals >= 2)"):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)

    def test_rejects_non_string_queries(self):
        with self.assertRaises(ValueError):
            parse(None)


class QueryParserIntegrationTests(unittest.TestCase):
    def test_nyr_query_selects_only_nyr_players(self):
        players = [
            Player("Alexis Lafrenière", "NYR", 17, 8),
            Player("Jonny Brodzinski", "NYR", 12, 3),
            Player("Adam Fox", "NYR", 10, 50),
            Player("NYR Outside Range", "NYR", 20, 10),
            Player("BOS Control", "BOS", 12, 10),
        ]
        statistics = Statistics(StubPlayerReader(players))

        matches = statistics.matches(
            parse("team = NYR and goals >= 10 and goals < 20")
        )

        self.assertEqual(
            ["Alexis Lafrenière", "Jonny Brodzinski", "Adam Fox"],
            [p.name for p in matches],
        )

    def test_mixed_phi_edm_query_selects_exact_matches(self):
        players = [
            Player("PHI Match", "PHI", 8, 10),
            Player("PHI Too Few Assists", "PHI", 8, 9),
            Player("PHI Too Many Goals", "PHI", 10, 10),
            Player("EDM Match", "EDM", 30, 20),
            Player("EDM Too Few Points", "EDM", 20, 20),
            Player("NYR Control", "NYR", 40, 30),
        ]
        statistics = Statistics(StubPlayerReader(players))

        query = (
            "team = PHI and assists >= 10 and goals < 10 "
            "or team = EDM and points >= 50"
        )
        matches = statistics.matches(parse(query))

        self.assertEqual(["PHI Match", "EDM Match"], [p.name for p in matches])


if __name__ == "__main__":
    unittest.main()
