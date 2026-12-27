from .storage import load_json

TOPICS = ("Stack", "Linear Queue", "Circular Queue", "Linked List",
          "Binary Search Tree", "Linear Search", "Binary Search", "Bubble Sort")


def get_all_topics():
    return list(TOPICS)


def get_topic(topic):
    content = load_json("learning_content.json", {})
    return content.get(topic)


def format_topic(topic):
    item = get_topic(topic)
    if item is None:
        return f"No learning content found for {topic}."
    lines = [topic, "=" * len(topic), "", item["definition"], "", "Working:"]
    lines.extend(f"{i}. {step}" for i, step in enumerate(item["working"], 1))
    for heading, key in (("Advantages", "advantages"), ("Disadvantages", "disadvantages"),
                         ("Applications", "applications")):
        lines.extend(["", heading + ":"])
        lines.extend(f"- {value}" for value in item[key])
    lines.extend(["", "Time / Space Complexity:"])
    lines.extend(f"- {key}: {value}" for key, value in item["complexity"].items())
    lines.extend(["", "Example:", item["example"]])
    return "\n".join(lines)
