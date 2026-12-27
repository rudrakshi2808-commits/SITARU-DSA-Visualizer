from .storage import load_json, save_json


def get_notes():
    return load_json("notes.json", [])


def add_note(topic, title, body):
    notes = get_notes()
    note = {"id": max((item.get("id", 0) for item in notes), default=0) + 1,
            "topic": topic, "title": title, "body": body}
    notes.append(note)
    save_json("notes.json", notes)
    return note


def delete_note(note_id):
    notes = get_notes()
    updated = [item for item in notes if item.get("id") != note_id]
    if len(updated) == len(notes):
        return False
    save_json("notes.json", updated)
    return True
