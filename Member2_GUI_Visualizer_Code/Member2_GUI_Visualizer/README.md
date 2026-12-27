# Member 2 - GUI & Visualization Module

This is the graphical-interface module for the Data Structure Visualizer project.
It uses Python's built-in Tkinter library; no external package is needed.

## Important: connect Member 1's code
This GUI imports the DSA classes from Member 1's folder. Keep both extracted folders
inside the same parent folder:

```text
Your_Project/
├── Member1_DSA_Core/
└── Member2_GUI_Visualizer/
```

The expected Member 1 folder name is `Member1_DSA_Core`. If you use a different
folder name, update `CORE_FOLDER_NAME` in `main.py`.

## Run
1. Extract both ZIP files into the same parent folder.
2. Open `Member2_GUI_Visualizer` in VS Code.
3. Open the terminal and run:

```bash
python main.py
```

If Member 1's folder is not found, the app will show a clear error message.

## Features
- Home screen and dashboard
- Stack, Linear Queue, Circular Queue, Linked List and BST visualizers
- Linear Search, Binary Search and Bubble Sort visualizers
- Step-by-step algorithm controls: Next Step, Reset and speed selection
- Input validation and operation messages
- Back-to-dashboard navigation

## Integration contract
The GUI calls the public methods from Member 1's modules:
- `Stack`: `push`, `pop`, `peek`, `display`, `clear`
- `LinearQueue`: `enqueue`, `dequeue`, `front`, `rear`, `display`, `clear`
- `CircularQueue`: `enqueue`, `dequeue`, `front`, `rear`, `display`, `clear`
- `LinkedList`: `insert_at_beginning`, `insert_at_end`, `insert_at_position`,
  `delete_by_value`, `search`, `display`, `clear`
- `BinarySearchTree`: `insert`, `delete`, `search`, `inorder`, `preorder`,
  `postorder`, `root`, `clear`

The BST drawing reads `root`, `left`, `right` and `data` from Member 1's BST nodes.

## Notes
- This module does not re-implement DSA logic. It calls Member 1's classes.
- The visualizer is a teaching interface, not a replacement for unit tests.
- Use integer input for the BST and searching/sorting demonstrations.
