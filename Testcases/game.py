import random

num_players = int(input("Enter number of players: "))
player_names = []
player_scores = [0] * num_players

for i in range(num_players):
    name = input(f"Enter name for Player {i+1}: ")
    player_names.append(name)

# Number of rounds and chances per round
rounds = 3
chances = 5

for round_num in range(1, rounds+1):
    print(f"\n--- Round {round_num} ---")
    for i in range(num_players):
        print(f"\n{player_names[i]}'s turn:")
        round_score = 0
        for chance_num in range(1, chances+1):
            number = random.randint(1, 6)
            print(f"Chance {chance_num}: You got {number}.")
            if number == 1:
                print("Oh no! You lose all points for this round.")
                round_score = 0
                break
            else:
                round_score += number
                if chance_num < chances:  # Only ask if chances remain
                    cont = input("Do you want to continue? (yes/no): ").strip().lower()
                    if cont != "yes":
                        print("You chose to stop. Your points for this round are safe.")
                        break
        player_scores[i] += round_score
        print(f"Total score so far: {player_scores[i]}")

# Show results
print("\n--- Game Over ---")
for i in range(num_players):
    print(f"{player_names[i]}: {player_scores[i]} points")

max_score = max(player_scores)
winners = [player_names[i] for i in range(num_players) if player_scores[i] == max_score]

if len(winners) == 1:
    print(f"Winner is: {winners}")
else:
    print("Tie between:", ", ".join(winners))

