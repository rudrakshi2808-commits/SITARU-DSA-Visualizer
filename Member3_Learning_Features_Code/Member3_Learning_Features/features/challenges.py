from .storage import load_json


def get_challenges(topic=None):
    challenges = load_json("challenges.json", [])
    if topic is None:
        return challenges
    return [item for item in challenges if item["topic"] == topic]
