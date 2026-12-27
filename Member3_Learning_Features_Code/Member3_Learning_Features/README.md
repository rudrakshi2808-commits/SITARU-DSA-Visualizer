# Member 3 - Learning Features & Data Management

This module provides the educational content, video search links, quiz system,
real-world examples, mini challenges, notes, comparison data and progress tracking.

## Requirements
- Python 3.9+
- Tkinter (normally included with standard Python installations)
- No external packages required.

## Run the standalone feature demo
```bash
python main.py
```

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Included features
- Topic-wise learning material for all five data structures and three algorithms
- YouTube search links opened through the browser
- Topic-wise MCQs with answer feedback and score
- Real-world applications
- Mini coding/practice challenges
- Save, read and delete personal notes
- Quiz history and topic completion progress
- JSON storage with safe defaults

## Integration with Member 2
The UI is separated from the data and feature logic. Member 2 can import the
feature window:

```python
from features.learning_app import LearningFeaturesWindow

# parent is a Tkinter Frame or Toplevel
LearningFeaturesWindow(parent).pack(fill="both", expand=True)
```

Or call individual functions directly:

```python
from features.learning_content import get_topic
from features.quiz import get_questions
from features.video_learning import open_video

print(get_topic("Stack"))
print(get_questions("Stack"))
open_video("Stack")
```

## Data files
The first run creates JSON files under `data/` if they do not already exist.
Keep the `data/` directory with the application so notes and progress persist.
