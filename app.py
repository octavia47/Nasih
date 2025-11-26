from flask import Flask, render_template, request, jsonify
from game_logic import Game

app = Flask(__name__)
game = Game()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/start', methods=['POST'])
def start_game():
    data = request.json
    player_names = data.get('players', [])
    if not player_names or len(player_names) < 2:
        return jsonify({"error": "At least 2 players are required"}), 400
    
    game.players = [] # Reset players
    game.scores = {}
    for name in player_names:
        game.add_player(name)
    
    game.start_game()
    return jsonify(game.get_state())

@app.route('/api/roll', methods=['POST'])
def roll_dice():
    result = game.roll_dice()
    if result is None:
        return jsonify({"error": "Game is over"}), 400
    
    state = game.get_state()
    state['roll_result'] = result
    return jsonify(state)

@app.route('/api/hold', methods=['POST'])
def hold():
    game.hold()
    return jsonify(game.get_state())

@app.route('/api/state', methods=['GET'])
def get_state():
    return jsonify(game.get_state())

@app.route('/api/reset', methods=['POST'])
def reset_game():
    # Reset game instance
    global game
    game = Game()
    return jsonify({"message": "Game reset"})

if __name__ == '__main__':
    app.run(debug=True)
