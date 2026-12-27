import webbrowser
from urllib.parse import quote_plus


def video_search_url(topic):
    query = f"{topic} data structure algorithm tutorial"
    return "https://www.youtube.com/results?search_query=" + quote_plus(query)


def open_video(topic):
    """Open a YouTube search results page for the selected topic."""
    return webbrowser.open(video_search_url(topic))
