# Don't run this until you've said your prediction out loud.

def tally(votes):
    counts = {}
    for vote in votes:
        name = vote.strip()
        counts[name] = counts.get(name, 0) + 1
    return counts

result = tally(["Ana", "ben ", "Ana", "Ben"])
print(result["Ben"])

# Prediction:
# Actual:
# Explanation:
