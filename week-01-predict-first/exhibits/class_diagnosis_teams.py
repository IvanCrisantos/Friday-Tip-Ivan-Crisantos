# Don't run this until you've said your prediction out loud.

class Team:
    def __init__(self, name, players):
        self.name = name
        self.players = players

starters = ["Ana", "Ben"]
red = Team("Red", starters)
blue = Team("Blue", starters)
red.players.append("Cruz")
print(blue.players)

# Prediction:
# Actual:
# Explanation:
