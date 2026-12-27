from .storage import load_json, save_json


def get_questions(topic):
    data = load_json("questions.json", {})
    return data.get(topic, [])


def check_answer(question, selected_index):
    correct = selected_index == question["answer"]
    return {
        "correct": correct,
        "correct_index": question["answer"],
        "explanation": question.get("explanation", "")
    }


def save_quiz_result(topic, score, total):
    history = load_json("quiz_history.json", [])
    history.append({"topic": topic, "score": score, "total": total})
    save_json("quiz_history.json", history)
    return history


def get_quiz_history():
    return load_json("quiz_history.json", [])
