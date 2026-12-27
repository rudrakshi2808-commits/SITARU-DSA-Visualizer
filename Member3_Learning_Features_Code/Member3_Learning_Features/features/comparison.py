from .learning_content import get_topic, get_all_topics


def get_comparison():
    result = {}
    for topic in get_all_topics():
        item = get_topic(topic)
        result[topic] = {
            "definition": item["definition"],
            "complexity": item["complexity"],
            "applications": item["applications"]
        }
    return result
