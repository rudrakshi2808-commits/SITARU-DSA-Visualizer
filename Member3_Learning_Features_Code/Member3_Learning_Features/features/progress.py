from .storage import load_json, save_json


def mark_topic_complete(topic):
    progress = load_json("progress.json", {"completed_topics": []})
    if topic not in progress["completed_topics"]:
        progress["completed_topics"].append(topic)
    save_json("progress.json", progress)
    return progress


def get_progress():
    progress = load_json("progress.json", {"completed_topics": []})
    history = load_json("quiz_history.json", [])
    completed = progress.get("completed_topics", [])
    total_questions = sum(item.get("total", 0) for item in history)
    total_correct = sum(item.get("score", 0) for item in history)
    best_percentage = max(
        (round(item["score"] * 100 / item["total"]) for item in history if item.get("total")),
        default=0
    )
    return {
        "completed_topics": completed,
        "completed_count": len(completed),
        "total_topics": 8,
        "quiz_attempts": len(history),
        "questions_answered": total_questions,
        "correct_answers": total_correct,
        "best_quiz_percentage": best_percentage
    }
