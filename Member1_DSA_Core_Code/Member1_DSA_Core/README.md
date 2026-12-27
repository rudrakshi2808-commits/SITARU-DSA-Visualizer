# Member 1 - DSA Core Engine

This folder contains the complete Python code for Member 1 of the Data Structure Visualizer project.

## Included modules
### Data structures
- Stack
- Linear Queue
- Circular Queue
- Singly Linked List
- Binary Search Tree (BST)

### Algorithms
- Linear Search
- Binary Search
- Bubble Sort

## Requirements
- Python 3.9 or newer
- No external libraries are required.

## How to run
Open this folder in VS Code, open the terminal, and run:

```bash
python demo.py
```

To run the tests:

```bash
python -m unittest discover -s tests -v
```

## How Member 2 can connect the GUI
Import the classes/functions from these modules. For example:

```python
from modules.stack import Stack

stack = Stack()
stack.push(10)
stack.push(20)
print(stack.display())  # [10, 20]
```

The GUI should call these methods and use their returned values to update the visual display. Do not duplicate the data-structure logic inside the GUI.

## Important method behaviour
- `pop()`, `dequeue()`, `peek()`, and unsuccessful `search()` return `None` when no value/result is available.
- Methods that return a boolean use `True` for success and `False` for failure.
- `display()` returns a copy/list of values, so the GUI can safely read it.
- BST traversal methods return Python lists.

## Folder structure

```text
Member1_DSA_Core/
├── modules/
│   ├── stack.py
│   ├── queue.py
│   ├── circular_queue.py
│   ├── linked_list.py
│   └── binary_search_tree.py
├── algorithms/
│   ├── linear_search.py
│   ├── binary_search.py
│   └── bubble_sort.py
├── tests/
│   ├── test_stack.py
│   ├── test_queues.py
│   ├── test_linked_list.py
│   ├── test_bst.py
│   └── test_algorithms.py
├── demo.py
└── README.md
```
