# SITARU – Interactive Data Structures & Algorithms Visualizer

SITARU is a Python-based learning project that brings together data-structure operations, algorithm demonstrations, visual interfaces, and learning-support features. The repository contains three team modules and an integrated Streamlit application.

## Features

- **Data structures:** Stack, Linear Queue, Circular Queue, Linked List, and Binary Search Tree.
- **Algorithms:** Linear Search, Binary Search, and Bubble Sort.
- **Learning support:** topic content, quizzes, notes, coding challenges, progress tracking, comparisons, and real-world applications.
- **Interfaces:** an integrated Streamlit application and a separate Tkinter GUI module.

## Team modules

| Module | Folder | Responsibility
|---|---|---|
| Module 1 – DSA Core Engine | `Member1_DSA_Core_Code/Member1_DSA_Core/` | Data-structure implementations, algorithms, demo, and unit tests. |
| Module 2 – GUI & Visualization | `Member2_GUI_Visualizer_Code/Member2_GUI_Visualizer/` | Tkinter graphical interface and visualizers. |
| Module 3 – Learning Features | `Member3_Learning_Features_Code/Member3_Learning_Features/` | Learning content, quizzes, notes, challenges, progress, and JSON storage. |

## Technology

- Python 3.9+ (Python version compatible with the installed Streamlit release is recommended)
- Streamlit (integrated web application)
- Tkinter (desktop GUI; normally included with standard Python installations)
- JSON (learning data and progress storage)
- Git and GitHub (team collaboration and version control)

## Run the integrated Streamlit application

From the repository root, create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Streamlit will print a local URL to open in your browser.

## Run the individual modules

**Module 1 – DSA Core demo** (from the repository root):

```bash
python Member1_DSA_Core_Code/Member1_DSA_Core/demo.py
```

**Module 1 – tests:**

```bash
cd Member1_DSA_Core_Code/Member1_DSA_Core
python -m unittest discover -s tests -v
```

**Module 2 – Tkinter GUI:**

```bash
python Member2_GUI_Visualizer_Code/Member2_GUI_Visualizer/main.py
```

A desktop environment is required for Tkinter windows.

**Module 3 – learning features demo:**

```bash
python Member3_Learning_Features_Code/Member3_Learning_Features/main.py
```

## Repository structure

```text
SITARU-DSA-Visualizer/
├── streamlit_app.py
├── requirements.txt
├── Member1_DSA_Core_Code/
│   └── Member1_DSA_Core/
├── Member2_GUI_Visualizer_Code/
│   └── Member2_GUI_Visualizer/
└── Member3_Learning_Features_Code/
    └── Member3_Learning_Features/
```

## Team contributions

This is a collaborative three-member project. Each member should update this section with their **real name, GitHub profile, and actual contributions** before the final public release.

- **Module 1 – DSA Core Engine:** [Member 1 name] – [GitHub profile]
- **Module 2 – GUI & Visualization:** [Member 2 name] – [GitHub profile]
- **Module 3 – Learning Features:** [Member 3 name] – [GitHub profile]

## Contributing

Please work on a separate branch, commit your changes with your own GitHub identity, and open a Pull Request for review before merging into `main`. Avoid committing generated cache files, local virtual environments, personal data, credentials, or API keys.

## Project status

This repository packages the supplied project source into a clearer GitHub-ready layout. Please run the application and module tests on your own machine before describing the project as fully tested or deployment-ready.
