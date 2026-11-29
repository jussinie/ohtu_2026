POINT_NAMES = {
    0: "Love",
    1: "Fifteen",
    2: "Thirty",
    3: "Forty"
}

class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def is_tied(self):
        return self.player1_score == self.player2_score

    def is_advantage_or_win(self):
        return self.player1_score >= 4 or self.player2_score >= 4

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.player1_score = self.player1_score + 1
        else:
            self.player2_score = self.player2_score + 1

    def get_score(self):
        if self.is_tied():
            return self.game_tied()
        elif self.is_advantage_or_win():
            return self.advantage_or_win_score()
        else:
            return self.player_has_less_than_four_points()

    def game_tied(self):
        if self.player1_score < 3:
            return f"{POINT_NAMES[self.player1_score]}-All"
        return "Deuce"

    def player_has_less_than_four_points(self):
        player1_score_name = POINT_NAMES[self.player1_score]
        player2_score_name = POINT_NAMES[self.player2_score]
        return f"{player1_score_name}-{player2_score_name}"

    def advantage_or_win_score(self):
        point_difference = self.player1_score - self.player2_score

        if point_difference == 1:
            score = f"Advantage {self.player1_name}"
        elif point_difference == -1:
            score = f"Advantage {self.player2_name}"
        elif point_difference >= 2:
            score = f"Win for {self.player1_name}"
        else:
            score = f"Win for {self.player2_name}"
        return score