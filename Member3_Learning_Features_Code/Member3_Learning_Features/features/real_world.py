from .learning_content import get_topic, get_all_topics


def get_applications(topic):
    content = get_topic(topic)
    return [] if content is None else content.get("applications", [])


def get_all_applications():
    return {topic: get_applications(topic) for topic in get_all_topics()}
