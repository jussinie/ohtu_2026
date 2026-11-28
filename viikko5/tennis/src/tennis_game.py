class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_score = self.player1_score + 1
        else:
            self.player2_score = self.player2_score + 1

    def get_score(self):
        if self.player1_score == self.player2_score:
            return self.game_tied()
        elif self.player1_score >= 4 or self.player2_score >= 4:
            return self.player_has_reached_four_points()
        else:
            return self.player_has_less_than_four_points()

    def game_tied(self):
        if self.player1_score == 0:
            score = "Love-All"
        elif self.player1_score == 1:
            score = "Fifteen-All"
        elif self.player1_score == 2:
            score = "Thirty-All"
        else:
            score = "Deuce"
        return score

    def player_has_less_than_four_points(self):
        score = ""
        for i in range(1, 3):
            if i == 1:
                player_score = self.player1_score
            else:
                score = score + "-"
                player_score = self.player2_score

            if player_score == 0:
                score = score + "Love"
            elif player_score == 1:
                score = score + "Fifteen"
            elif player_score == 2:
                score = score + "Thirty"
            elif player_score == 3:
                score = score + "Forty"
        return score

    def player_has_reached_four_points(self):
        minus_result = self.player1_score - self.player2_score

        if minus_result == 1:
            score = "Advantage player1"
        elif minus_result == -1:
            score = "Advantage player2"
        elif minus_result >= 2:
            score = "Win for player1"
        else:
            score = "Win for player2"
        return score