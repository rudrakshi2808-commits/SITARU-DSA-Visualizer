"""Entry point for Member 2's GUI module.

Run from the repository root with:
    python Member2_GUI_Visualizer_Code/Member2_GUI_Visualizer/main.py
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
CORE_ROOT = ROOT / "Member1_DSA_Core_Code" / "Member1_DSA_Core"
FEATURE_ROOT = ROOT / "Member3_Learning_Features_Code" / "Member3_Learning_Features"

if not CORE_ROOT.exists():
    raise FileNotFoundError(f"Member 1 DSA core folder not found: {CORE_ROOT}")
sys.path.insert(0, str(CORE_ROOT))
if FEATURE_ROOT.exists():
    sys.path.insert(0, str(FEATURE_ROOT))

from modules.stack import Stack
from modules.queue import LinearQueue
from modules.circular_queue import CircularQueue
from modules.linked_list import LinkedList
from modules.binary_search_tree import BinarySearchTree
from gui.app import DataStructureVisualizerApp

if __name__ == "__main__":
    app = DataStructureVisualizerApp(
        Stack, LinearQueue, CircularQueue, LinkedList, BinarySearchTree
    )
    app.mainloop()
