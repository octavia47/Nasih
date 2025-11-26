import random

class Game:
    def __init__(self):
        self.players = []
        self.scores = {}
        self.current_player_index = 0
        self.current_round = 1
        self.max_rounds = 3
        self.max_chances = 5
        self.current_turn_score = 0
        self.chances_taken = 0
        self.game_over = False
        self.winner = None
        self.logs = []

    def add_player(self, name):
        self.players.append(name)
        self.scores[name] = 0

    def start_game(self):
        if not self.players:
            raise ValueError("No players added")
        self.current_player_index = 0
        self.current_round = 1
        self.current_turn_score = 0
        self.chances_taken = 0
        self.game_over = False
        self.winner = None
        self.logs = [f"Game started with {len(self.players)} players."]

    def get_current_player(self):
        return self.players[self.current_player_index]

    def roll_dice(self):
        if self.game_over:
            return None

        number = random.randint(1, 6)
        self.chances_taken += 1
        player = self.get_current_player()

        self.logs.append(f"{player} rolled a {number}.")

        if number == 1:
            self.logs.append(f"Oh no! {player} rolled a 1 and lost turn points.")
            self.current_turn_score = 0
            self._next_turn()
            return {"rolled": number, "turn_score": 0, "status": "bust"}
        else:
            self.current_turn_score += number
            if self.chances_taken >= self.max_chances:
                self.logs.append(f"{player} used all chances. Turn over.")
                self.hold() # Auto hold if max chances reached
                return {"rolled": number, "turn_score": self.current_turn_score, "status": "max_chances"}
            
            return {"rolled": number, "turn_score": self.current_turn_score, "status": "continue"}

    def hold(self):
        if self.game_over:
            return

        player = self.get_current_player()
        self.scores[player] += self.current_turn_score
        self.logs.append(f"{player} held. Total score: {self.scores[player]}")
        self._next_turn()

    def _next_turn(self):
        self.current_turn_score = 0
        self.chances_taken = 0
        self.current_player_index += 1

        if self.current_player_index >= len(self.players):
            self.current_player_index = 0
            self.current_round += 1
            self.logs.append(f"--- Round {self.current_round} ---")

        if self.current_round > self.max_rounds:
            self.game_over = True
            self._determine_winner()

    def _determine_winner(self):
        max_score = -1
        winners = []
        for player, score in self.scores.items():
            if score > max_score:
                max_score = score
                winners = [player]
            elif score == max_score:
                winners.append(player)
        
        if len(winners) == 1:
            self.winner = winners[0]
            self.logs.append(f"Game Over! Winner: {self.winner} with {max_score} points.")
        else:
            self.winner = "Tie: " + ", ".join(winners)
            self.logs.append(f"Game Over! It's a tie between {', '.join(winners)} with {max_score} points.")

    def get_state(self):
        return {
            "players": self.players,
            "scores": self.scores,
            "current_player": self.get_current_player() if not self.game_over else None,
            "current_round": self.current_round if not self.game_over else "Game Over",
            "current_turn_score": self.current_turn_score,
            "chances_taken": self.chances_taken,
            "max_chances": self.max_chances,
            "game_over": self.game_over,
            "winner": self.winner,
            "logs": self.logs[-5:] # Return last 5 logs
        }
