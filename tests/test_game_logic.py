import unittest
from game_logic import Game

class TestGameLogic(unittest.TestCase):
    def setUp(self):
        self.game = Game()
        self.game.add_player("Alice")
        self.game.add_player("Bob")
        self.game.start_game()

    def test_initial_state(self):
        self.assertEqual(self.game.current_round, 1)
        self.assertEqual(self.game.current_player_index, 0)
        self.assertEqual(self.game.scores["Alice"], 0)
        self.assertEqual(self.game.scores["Bob"], 0)

    def test_roll_dice(self):
        # Mock random to control dice roll
        import random
        original_randint = random.randint
        random.randint = lambda a, b: 4 # Always roll 4
        
        try:
            result = self.game.roll_dice()
            self.assertEqual(result["rolled"], 4)
            self.assertEqual(result["turn_score"], 4)
            self.assertEqual(self.game.current_turn_score, 4)
        finally:
            random.randint = original_randint

    def test_roll_one(self):
        # Mock random to roll 1
        import random
        original_randint = random.randint
        random.randint = lambda a, b: 1
        
        try:
            result = self.game.roll_dice()
            self.assertEqual(result["rolled"], 1)
            self.assertEqual(result["turn_score"], 0)
            self.assertEqual(self.game.current_turn_score, 0)
            # Should switch player
            self.assertEqual(self.game.get_current_player(), "Bob")
        finally:
            random.randint = original_randint

    def test_hold(self):
        self.game.current_turn_score = 10
        self.game.hold()
        self.assertEqual(self.game.scores["Alice"], 10)
        self.assertEqual(self.game.get_current_player(), "Bob")

if __name__ == '__main__':
    unittest.main()
