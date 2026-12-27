from __future__ import annotations

import json
import sys
import time
from pathlib import Path
from typing import Any

import streamlit as st
import streamlit.components.v1 as components

# -----------------------------------------------------------------------------
# Project paths
# -----------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parent
CORE_ROOT = ROOT / "Member1_DSA_Core_Code" / "Member1_DSA_Core"
FEATURE_ROOT = ROOT / "Member3_Learning_Features_Code" / "Member3_Learning_Features"

sys.path.insert(0, str(CORE_ROOT))
sys.path.insert(0, str(FEATURE_ROOT))

from modules.stack import Stack
from modules.queue import LinearQueue
from modules.circular_queue import CircularQueue
from modules.linked_list import LinkedList
from modules.binary_search_tree import BinarySearchTree
from algorithms.linear_search import linear_search
from algorithms.binary_search import binary_search
from algorithms.bubble_sort import bubble_sort

from features.learning_content import get_all_topics, get_topic
from features.quiz import get_questions, check_answer, save_quiz_result, get_quiz_history
from features.notes import get_notes, add_note, delete_note
from features.progress import mark_topic_complete, get_progress
from features.real_world import get_applications
from features.video_learning import video_search_url
from features.storage import load_json

# -----------------------------------------------------------------------------
# Page configuration + theme
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="SITARU | DSA Visualizer",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
    --bg: #f5f7fb;
    --card: #ffffff;
    --ink: #172554;
    --muted: #64748b;
    --primary: #2563eb;
    --primary2: #7c3aed;
    --line: #e2e8f0;
    --success: #16a34a;
    --danger: #dc2626;
}

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background: linear-gradient(180deg, #f8faff 0%, #f5f7fb 52%, #eef3f9 100%); }
.block-container { max-width: 1450px; padding-top: 1.5rem; padding-bottom: 4rem; }

[data-testid="stSidebar"] {
    background: #0f172a;
    border-right: 1px solid rgba(255,255,255,.08);
}
[data-testid="stSidebar"] * { color: #e2e8f0 !important; }
[data-testid="stSidebar"] .stButton > button {
    background: transparent; border: 1px solid transparent; color: #cbd5e1 !important;
    text-align: left; border-radius: 10px; padding: .65rem .8rem;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(255,255,255,.08); border-color: rgba(255,255,255,.08);
}

.brand { display:flex; align-items:center; gap:12px; margin: 8px 0 24px; }
.brand-mark { width:42px; height:42px; border-radius:13px; display:grid; place-items:center;
    background:linear-gradient(135deg,#2563eb,#7c3aed); color:white; font-size:21px; box-shadow:0 10px 30px rgba(37,99,235,.3); }
.brand-name { font-family:'Space Grotesk'; font-size:22px; font-weight:700; color:white; }
.brand-sub { font-size:11px; color:#94a3b8 !important; letter-spacing:.08em; text-transform:uppercase; }

.hero { border-radius:24px; padding:34px 38px; color:white; overflow:hidden; position:relative;
    background:linear-gradient(120deg,#172554 0%,#1e3a8a 45%,#4c1d95 100%);
    box-shadow:0 24px 60px rgba(30,58,138,.22); }
.hero:after { content:""; position:absolute; width:300px; height:300px; right:-100px; top:-120px; border-radius:50%; background:rgba(255,255,255,.08); }
.hero h1 { font-family:'Space Grotesk'; font-size:42px; margin:0 0 8px; position:relative; z-index:1; }
.hero p { color:#dbeafe; max-width:720px; font-size:15px; line-height:1.7; position:relative; z-index:1; }
.pill { display:inline-block; padding:7px 12px; border-radius:999px; background:rgba(255,255,255,.12); border:1px solid rgba(255,255,255,.16); font-size:12px; margin-bottom:12px; position:relative; z-index:1; }

.section-title { font-family:'Space Grotesk'; color:var(--ink); font-size:25px; font-weight:700; margin:28px 0 6px; }
.section-sub { color:var(--muted); font-size:14px; margin-bottom:16px; }

.card { background:white; border:1px solid var(--line); border-radius:18px; padding:20px; box-shadow:0 8px 28px rgba(15,23,42,.055); height:100%; }
.card:hover { border-color:#bfdbfe; box-shadow:0 14px 36px rgba(37,99,235,.10); }
.card-icon { font-size:28px; margin-bottom:12px; }
.card h3 { color:var(--ink); margin:0 0 5px; font-family:'Space Grotesk'; }
.card p { color:var(--muted); font-size:13px; line-height:1.55; }
.card-tag { color:#2563eb; font-size:11px; font-weight:700; text-transform:uppercase; letter-spacing:.08em; }

.metric { background:white; border:1px solid var(--line); border-radius:16px; padding:18px; }
.metric-value { font-family:'Space Grotesk'; color:var(--ink); font-size:30px; font-weight:700; }
.metric-label { color:var(--muted); font-size:12px; margin-top:3px; }

.info { background:#eff6ff; border:1px solid #bfdbfe; border-radius:14px; padding:13px 15px; color:#1e3a8a; font-size:13px; }
.success { background:#f0fdf4; border:1px solid #bbf7d0; border-radius:14px; padding:13px 15px; color:#166534; font-size:13px; }
.warning { background:#fffbeb; border:1px solid #fde68a; border-radius:14px; padding:13px 15px; color:#92400e; font-size:13px; }

.ds-box { display:inline-flex; min-width:80px; height:54px; padding:0 16px; margin:6px;
    align-items:center; justify-content:center; border:2px solid #93c5fd; border-radius:12px;
    background:linear-gradient(180deg,#eff6ff,#dbeafe); color:#172554; font-weight:800; box-shadow:0 6px 15px rgba(37,99,235,.08); }
.ds-arrow { display:inline-block; color:#64748b; font-size:20px; font-weight:700; vertical-align:middle; }
.stack-wrap { display:flex; flex-direction:column-reverse; align-items:center; gap:0; padding:16px; min-height:260px; justify-content:flex-start; }
.stack-item { width:150px; height:48px; display:grid; place-items:center; border:2px solid #60a5fa; background:#eff6ff; color:#172554; font-weight:800; border-radius:10px; margin:4px; }
.top-label { color:#dc2626; font-size:11px; font-weight:800; letter-spacing:.08em; margin-left:160px; }

.complexity { display:flex; gap:10px; flex-wrap:wrap; margin:10px 0; }
.badge { padding:6px 10px; background:#f1f5f9; border:1px solid #e2e8f0; border-radius:999px; color:#334155; font-size:12px; }

div.stButton > button { border-radius:10px; font-weight:600; min-height:42px; }
button[kind="primary"] { background:linear-gradient(135deg,#2563eb,#4f46e5); border:none; }

.small-note { color:#64748b; font-size:11px; }
.footer { text-align:center; color:#94a3b8; font-size:11px; margin-top:45px; }
.topbar { display:flex; justify-content:space-between; align-items:center; gap:18px; padding:12px 0 6px; }
.breadcrumb { color:#64748b; font-size:12px; }
.breadcrumb strong { color:#172554; }
.status-dot { display:inline-block; width:8px; height:8px; border-radius:50%; background:#22c55e; margin-right:7px; box-shadow:0 0 0 4px rgba(34,197,94,.12); }
.workspace { background:rgba(255,255,255,.72); border:1px solid rgba(226,232,240,.9); border-radius:18px; padding:16px 18px; margin:12px 0 20px; backdrop-filter:blur(10px); }
.empty-state { text-align:center; padding:34px 20px; color:#64748b; }
.result-card { border:1px solid #dbeafe; background:linear-gradient(135deg,#f8fbff,#eef2ff); border-radius:16px; padding:18px; }
.result-card h3 { margin:0 0 5px; color:#172554; }
.result-card p { margin:0; color:#64748b; font-size:13px; }
@media (max-width: 900px) { .hero h1 {font-size:32px;} .block-container {padding-left:1rem; padding-right:1rem;} }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Session state
# -----------------------------------------------------------------------------

def init_state():
    defaults = {
        "page": "Dashboard",
        "structure": None,
        "algorithm": None,
        "quiz_topic": None,
        "quiz_index": 0,
        "quiz_score": 0,
        "quiz_answered": False,
        "quiz_feedback": "",
        "quiz_saved": False,
        "algo_values": [],
        "algo_steps": [],
        "algo_step_index": 0,
        "algo_prepared": False,
        "algo_message": "",
        "structure_objects": {},
        "operation_log": [],
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()


def go(page: str):
    st.session_state.page = page
    st.session_state.structure = None
    st.session_state.algorithm = None
    st.rerun()


def get_structure(name: str):
    if name not in st.session_state.structure_objects:
        if name == "Circular Queue":
            obj = CircularQueue(8)
        else:
            cls = {
                "Stack": Stack,
                "Linear Queue": LinearQueue,
                "Linked List": LinkedList,
                "Binary Search Tree": BinarySearchTree,
            }[name]
            obj = cls()
        st.session_state.structure_objects[name] = obj
    return st.session_state.structure_objects[name]


def parse_value(raw: str):
    raw = str(raw).strip()
    if not raw:
        raise ValueError("Please enter a value.")
    try:
        return int(raw)
    except ValueError:
        return raw


def log_operation(message: str):
    st.session_state.operation_log.insert(0, message)
    st.session_state.operation_log = st.session_state.operation_log[:8]


def metric_cards(items):
    cols = st.columns(len(items))
    for col, (value, label) in zip(cols, items):
        with col:
            st.markdown(f'<div class="metric"><div class="metric-value">{value}</div><div class="metric-label">{label}</div></div>', unsafe_allow_html=True)


def render_values(values, mode="horizontal"):
    """Render a normal linear structure or the Stack without reversing its meaning."""
    if not values:
        st.markdown('<div class="info">The structure is empty. Perform an operation to add data.</div>', unsafe_allow_html=True)
        return

    if mode == "stack":
        # Member 1 Stack.display() returns values from BOTTOM -> TOP.
        # Therefore we render the reversed list from TOP -> BOTTOM.
        html = '<div style="display:flex;flex-direction:column;align-items:center;padding:24px 16px 12px;min-height:270px;">'
        html += '<div style="color:#dc2626;font-size:11px;font-weight:800;letter-spacing:.08em;margin-bottom:8px;">TOP</div>'
        for value in reversed(values):
            html += f'<div class="stack-item">{value}</div>'
        html += '<div style="margin-top:8px;color:#64748b;font-size:11px;font-weight:700;letter-spacing:.06em;">BOTTOM</div></div>'
        st.markdown(html, unsafe_allow_html=True)
        return

    html = '<div style="padding:24px 10px;text-align:center;overflow-x:auto;white-space:nowrap;">'
    for i, value in enumerate(values):
        html += f'<span class="ds-box">{value}</span>'
        if i < len(values) - 1:
            html += '<span class="ds-arrow" aria-hidden="true">→</span>'
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)


def render_linear_queue(obj):
    """Render LinearQueue in true FIFO direction: FRONT -> REAR."""
    values = obj.display()
    if not values:
        st.markdown('<div class="info">Queue is empty.</div>', unsafe_allow_html=True)
        return

    html = '<div style="padding:26px 10px 12px;overflow-x:auto;">'
    html += '<div style="display:flex;align-items:center;justify-content:center;min-width:max-content;">'
    for i, value in enumerate(values):
        if i == 0:
            html += '<div style="margin-right:10px;color:#16a34a;font-size:11px;font-weight:800;letter-spacing:.08em;">FRONT</div>'
        html += f'<div class="ds-box">{value}</div>'
        if i < len(values) - 1:
            html += '<div class="ds-arrow">→</div>'
    html += '<div style="margin-left:10px;color:#dc2626;font-size:11px;font-weight:800;letter-spacing:.08em;">REAR</div>'
    html += '</div></div>'
    st.markdown(html, unsafe_allow_html=True)


def render_circular_queue(obj):
    """Render the physical circular array and clearly mark logical FRONT/REAR."""
    if obj.is_empty():
        st.markdown('<div class="info">Circular Queue is empty. FRONT and REAR are reset.</div>', unsafe_allow_html=True)
        return

    values = obj.items
    front_i = obj.front_index
    rear_i = obj.rear_index

    html = '<div style="padding:24px 8px 18px;overflow-x:auto;">'
    html += '<div style="display:flex;justify-content:center;gap:8px;min-width:max-content;">'
    for i, value in enumerate(values):
        occupied = value is not None
        border = '#2563eb' if occupied else '#cbd5e1'
        bg = '#eff6ff' if occupied else '#f8fafc'
        text_color = '#172554' if occupied else '#94a3b8'
        if i == front_i and i == rear_i:
            label = '<div style="color:#16a34a;font-size:10px;font-weight:800;margin-top:7px;">FRONT / REAR</div>'
        elif i == front_i:
            label = '<div style="color:#16a34a;font-size:10px;font-weight:800;margin-top:7px;">FRONT</div>'
        elif i == rear_i:
            label = '<div style="color:#dc2626;font-size:10px;font-weight:800;margin-top:7px;">REAR</div>'
        else:
            label = '<div style="height:17px;margin-top:7px;"></div>'
        display_value = value if occupied else '—'
        html += f"<div style='text-align:center;min-width:78px;'><div style='font-size:10px;color:#64748b;margin-bottom:5px;'>index {i}</div><div style='width:72px;height:52px;display:grid;place-items:center;border:2px solid {border};border-radius:12px;background:{bg};color:{text_color};font-weight:800;'>{display_value}</div>{label}</div>"
    html += '</div>'
    html += '<div style="text-align:center;margin-top:22px;color:#64748b;font-size:12px;font-weight:700;">FIFO / DEQUEUE ORDER</div>'
    html += '<div style="display:flex;align-items:center;justify-content:center;min-width:max-content;margin-top:6px;">'
    fifo = obj.display()
    for i, value in enumerate(fifo):
        html += f'<span class="ds-box">{value}</span>'
        if i < len(fifo) - 1:
            html += '<span class="ds-arrow">→</span>'
    html += '</div></div>'
    st.markdown(html, unsafe_allow_html=True)

def _bst_positions(root):
    """Give each BST node an x/y position based on its actual left/right path."""
    positions = {}

    def walk(node, depth, left, right):
        if node is None:
            return
        x = (left + right) / 2
        y = 48 + depth * 92
        positions[id(node)] = (x, y)
        walk(node.left, depth + 1, left, x)
        walk(node.right, depth + 1, x, right)

    walk(root, 0, 0.06, 0.94)
    return positions


def render_bst(obj):
    """Render BST with geometry that always respects the BST left/right relationship."""
    if obj.root is None:
        st.markdown('<div class="info">BST is empty. Insert values to build the tree.</div>', unsafe_allow_html=True)
        return

    positions = _bst_positions(obj.root)
    max_depth = max(round((y - 48) / 92) for _, y in positions.values())
    width = 900
    height = max(270, (max_depth + 1) * 92 + 70)
    node_r = 27

    nodes = []
    lines = []
    stack = [obj.root]
    while stack:
        node = stack.pop()
        if node is None:
            continue
        x, y = positions[id(node)]
        nodes.append(
            f'<circle cx="{x * width:.1f}" cy="{y:.1f}" r="{node_r}" fill="#eef2ff" stroke="#818cf8" stroke-width="2.5"/>'
            f'<text x="{x * width:.1f}" y="{y + 6:.1f}" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-size="16" font-weight="800" fill="#172554">{node.data}</text>'
        )
        for child in (node.left, node.right):
            if child is not None:
                cx, cy = positions[id(child)]
                lines.append(
                    f'<line x1="{x * width:.1f}" y1="{y + node_r:.1f}" x2="{cx * width:.1f}" y2="{cy - node_r:.1f}" stroke="#94a3b8" stroke-width="2.5"/>'
                )
                stack.append(child)

    svg = (
        '<div style="width:100%;overflow:auto;border:1px solid #e2e8f0;border-radius:16px;background:#fff;">'
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">'
        '<rect width="100%" height="100%" fill="#ffffff"/>'
        + ''.join(lines) + ''.join(nodes) +
        '</svg></div>'
    )
    components.html(svg, height=height + 18, scrolling=True)


# -----------------------------------------------------------------------------
# Shared UI helpers
# -----------------------------------------------------------------------------
def page_header(title: str, subtitle: str, section: str = "Workspace"):
    st.markdown(
        f'<div class="topbar"><div class="breadcrumb">SITARU &nbsp;/&nbsp; {section} &nbsp;/&nbsp; <strong>{title}</strong></div>'
        '<div class="breadcrumb"><span class="status-dot"></span>Interactive mode</div></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="section-title">{title}</div><div class="section-sub">{subtitle}</div>',
        unsafe_allow_html=True,
    )

def show_activity():
    if st.session_state.operation_log:
        with st.expander("Recent activity", expanded=False):
            for i, msg in enumerate(st.session_state.operation_log[:6], 1):
                st.markdown(f"**{i}.** {msg}")

def reset_current_structure(name: str):
    obj = get_structure(name)
    obj.clear()
    log_operation(f"{name} reset.")


# -----------------------------------------------------------------------------
# Sidebar
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown('''<div class="brand"><div class="brand-mark">🧠</div><div><div class="brand-name">SITARU</div><div class="brand-sub">DSA Learning Studio</div></div></div>''', unsafe_allow_html=True)

    nav = [
        ("🏠", "Dashboard"),
        ("🧩", "DSA Visualizer"),
        ("⚡", "Algorithms"),
        ("📚", "Learning Centre"),
        ("📝", "Quiz"),
        ("🎯", "Challenges"),
        ("📒", "My Notes"),
        ("📊", "Progress"),
        ("🔎", "Comparison"),
    ]
    for icon, label in nav:
        if st.button(f"{icon}  {label}", key=f"nav_{label}", use_container_width=True):
            go(label)
    st.markdown("<hr style='border-color:rgba(255,255,255,.12);'>", unsafe_allow_html=True)
    st.caption("Python • Streamlit • DSA Core")

# -----------------------------------------------------------------------------
# Dashboard
# -----------------------------------------------------------------------------
def dashboard():
    page_header("Dashboard", "Your central workspace for learning, visualizing and practicing DSA.", "Home")
    st.markdown('''<div class="hero"><span class="pill">INTERACTIVE DSA PLATFORM</span><h1>Learn. Visualize. Practice.</h1><p>SITARU turns data structures and algorithms into interactive visual experiences. Explore operations, understand each step, test your knowledge, and track your progress.</p></div>''', unsafe_allow_html=True)
    p = get_progress()
    st.markdown(f'<div class="info" style="margin-top:14px"><b>Learning status:</b> {p["completed_count"]}/{p["total_topics"]} topics completed • {p["quiz_attempts"]} quiz attempts • {p["best_quiz_percentage"]}% best score</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Your DSA workspace</div><div class="section-sub">Everything from the original project is organized into one clean interface.</div>', unsafe_allow_html=True)
    metric_cards([(5,"Data Structures"),(3,"Algorithms"),(8,"Learning Topics"),(p["completed_count"],"Topics Completed")])

    st.markdown('<div class="section-title">Explore Data Structures</div>', unsafe_allow_html=True)
    cards = [
        ("🥞", "Stack", "LIFO structure with push, pop and peek operations."),
        ("↔️", "Linear Queue", "FIFO structure with enqueue and dequeue operations."),
        ("🔄", "Circular Queue", "Fixed-capacity queue with wrap-around behavior."),
        ("🔗", "Linked List", "Node-based structure with insertion, deletion and search."),
        ("🌳", "Binary Search Tree", "Hierarchical structure for ordered insertion and search."),
    ]
    cols = st.columns(3)
    for i, (icon, title, desc) in enumerate(cards):
        with cols[i % 3]:
            st.markdown(f'<div class="card"><div class="card-icon">{icon}</div><div class="card-tag">Data Structure</div><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)
            if st.button(f"Open {title}", key=f"open_ds_{title}", use_container_width=True):
                st.session_state.structure = title
                st.session_state.page = "DSA Visualizer"
                st.rerun()

    st.markdown('<div class="section-title">Algorithms</div>', unsafe_allow_html=True)
    acards = [
        ("🔍", "Linear Search", "Sequentially checks each value until the target is found."),
        ("🎯", "Binary Search", "Searches a sorted list by repeatedly halving the search range."),
        ("🫧", "Bubble Sort", "Sorts values through repeated adjacent comparisons and swaps."),
    ]
    cols = st.columns(3)
    for i, (icon, title, desc) in enumerate(acards):
        with cols[i]:
            st.markdown(f'<div class="card"><div class="card-icon">{icon}</div><div class="card-tag">Algorithm</div><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)
            if st.button(f"Open {title}", key=f"open_alg_{title}", use_container_width=True):
                st.session_state.algorithm = title
                st.session_state.page = "Algorithms"
                st.rerun()

    st.markdown('<div class="section-title">Quick start</div>', unsafe_allow_html=True)
    q1, q2, q3 = st.columns(3)
    with q1:
        if st.button("🧩  Visualize a structure", use_container_width=True, type="primary"):
            go("DSA Visualizer")
    with q2:
        if st.button("📚  Start learning", use_container_width=True):
            go("Learning Centre")
    with q3:
        if st.button("📝  Take a quiz", use_container_width=True):
            go("Quiz")

# -----------------------------------------------------------------------------
# DSA visualizer
# -----------------------------------------------------------------------------
def _value_from_state(key):
    return st.session_state.get(key, "")


def _push_stack_callback():
    key = "stack_value"
    raw = _value_from_state(key)
    try:
        v = parse_value(raw)
        obj = get_structure("Stack")
        ok = obj.push(v)
        log_operation(f"Pushed {v}" if ok else "Push failed: stack is full.")
        if ok:
            st.session_state[key] = ""
    except ValueError as e:
        st.session_state["dsa_input_error"] = str(e)


def _enqueue_callback(name):
    key = "linear_queue_value" if name == "Linear Queue" else "circular_queue_value"
    raw = _value_from_state(key)
    try:
        v = parse_value(raw)
        obj = get_structure(name)
        ok = obj.enqueue(v)
        log_operation(f"Enqueued {v}" if ok else "Enqueue failed: queue is full.")
        if ok:
            st.session_state[key] = ""
    except ValueError as e:
        st.session_state["dsa_input_error"] = str(e)


def _insert_linked_list_callback():
    raw = _value_from_state("ll_value")
    try:
        v = parse_value(raw)
        obj = get_structure("Linked List")
        action = st.session_state.get("ll_insert_mode", "At End")
        pos = int(st.session_state.get("ll_position", 0))
        if action == "At End":
            ok = obj.insert_at_end(v)
        elif action == "At Beginning":
            ok = obj.insert_at_beginning(v)
        else:
            ok = obj.insert_at_position(v, pos)
        log_operation(f"Inserted {v}" if ok else "Insertion failed.")
        if ok:
            st.session_state["ll_value"] = ""
    except ValueError as e:
        st.session_state["dsa_input_error"] = str(e)


def _bst_insert_callback():
    raw = _value_from_state("bst_value")
    try:
        v = parse_value(raw)
        obj = get_structure("Binary Search Tree")
        ok = obj.insert(v)
        log_operation(f"Inserted {v}" if ok else f"{v} already exists.")
        if ok:
            st.session_state["bst_value"] = ""
    except ValueError as e:
        st.session_state["dsa_input_error"] = str(e)


def _clear_stack_callback():
    get_structure("Stack").clear()
    st.session_state["stack_value"] = ""
    st.session_state["dsa_input_error"] = ""
    log_operation("Stack cleared.")


def _clear_queue_callback(name):
    get_structure(name).clear()
    key = "linear_queue_value" if name == "Linear Queue" else "circular_queue_value"
    st.session_state[key] = ""
    st.session_state["dsa_input_error"] = ""
    log_operation(f"{name} cleared.")


def _clear_linked_list_callback():
    get_structure("Linked List").clear()
    st.session_state["ll_value"] = ""
    st.session_state["ll_delete"] = ""
    st.session_state["ll_position"] = 0
    st.session_state["dsa_input_error"] = ""
    log_operation("Linked List cleared.")


def _clear_bst_callback():
    get_structure("Binary Search Tree").clear()
    st.session_state["bst_value"] = ""
    st.session_state["dsa_input_error"] = ""
    log_operation("BST cleared.")


def _reset_structure_callback(name):
    get_structure(name).clear()
    keys = {
        "Stack": ["stack_value"],
        "Linear Queue": ["linear_queue_value"],
        "Circular Queue": ["circular_queue_value"],
        "Linked List": ["ll_value", "ll_delete", "ll_position"],
        "Binary Search Tree": ["bst_value"],
    }
    for key in keys.get(name, []):
        st.session_state[key] = 0 if key == "ll_position" else ""
    st.session_state["dsa_input_error"] = ""
    st.session_state["operation_log"] = []
    log_operation(f"{name} reset.")


def structure_page():
    names = ["Stack", "Linear Queue", "Circular Queue", "Linked List", "Binary Search Tree"]
    if st.session_state.structure not in names:
        st.session_state.structure = st.selectbox("Choose a data structure", names)
    else:
        selected = st.selectbox("Choose a data structure", names, index=names.index(st.session_state.structure))
        if selected != st.session_state.structure:
            st.session_state.structure = selected
            st.rerun()

    name = st.session_state.structure
    obj = get_structure(name)
    page_header(f"{name} Visualizer", "Operate on the existing Member 1 DSA implementation and see the result instantly.", "DSA Visualizer")
    st.markdown('<div class="workspace"><b>How to use:</b> perform an operation above, then observe the live structure below. The underlying DSA class remains unchanged; this screen only controls and visualizes it.</div>', unsafe_allow_html=True)

    if name == "Stack":
        metric_cards([(obj.size() if hasattr(obj, "size") else len(obj.display()), "Current Size"),(obj.peek() if obj.peek() is not None else "—","Top Element"),("LIFO","Rule")])
        st.markdown("### Operations")
        st.caption("Type a value and click PUSH. Press Enter or click PUSH to perform the operation. After a successful PUSH, the field is cleared automatically. After a successful PUSH, the field is cleared automatically.")
        c1, c2, c3, c4 = st.columns([2,1,1,1])
        with c1:
            st.text_input("Value", key="stack_value")
        with c2:
            st.button("PUSH", type="primary", use_container_width=True, on_click=_push_stack_callback)
        with c3:
            if st.button("POP", use_container_width=True):
                result = obj.pop(); msg = f"Popped {result}" if result is not None else "Stack is empty."; log_operation(msg)
        with c4:
            if st.button("PEEK", use_container_width=True):
                result = obj.peek(); log_operation(f"Top = {result}" if result is not None else "Stack is empty.")
        c5, c6 = st.columns([1,4])
        with c5:
            st.button("CLEAR", use_container_width=True, on_click=_clear_stack_callback)
        with c6:
            if st.session_state.operation_log: st.caption(" • ".join(st.session_state.operation_log[:4]))
        input_error = st.session_state.pop("dsa_input_error", "")
        if input_error:
            st.error(input_error)
        st.markdown("### Live Visualization")
        r1, r2 = st.columns([1, 5])
        with r1:
            st.button("↺ Reset Stack", use_container_width=True, on_click=_reset_structure_callback, args=(name,))
        st.markdown('<div class="card">', unsafe_allow_html=True); render_values(obj.display(), "stack"); st.markdown('</div>', unsafe_allow_html=True)
        show_activity()

    elif name in ("Linear Queue", "Circular Queue"):
        cap = getattr(obj, "capacity", None)
        metric_cards([(obj.size(),"Current Size"),(cap if cap is not None else "∞","Capacity"),(obj.front() if obj.front() is not None else "—","Front")])
        st.markdown("### Operations")
        st.caption("Type a value and click ENQUEUE. Press Enter or click ENQUEUE to perform the operation. Values are cleared only after a successful insertion.")
        c1, c2, c3, c4, c5 = st.columns([2,1,1,1,1])
        input_key = "linear_queue_value" if name == "Linear Queue" else "circular_queue_value"
        with c1:
            st.text_input("Value", key=input_key)
        with c2:
            st.button("ENQUEUE", type="primary", use_container_width=True, on_click=_enqueue_callback, args=(name,))
        with c3:
            if st.button("DEQUEUE", use_container_width=True):
                result = obj.dequeue(); log_operation(f"Dequeued {result}" if result is not None else "Queue is empty.")
        with c4:
            if st.button("FRONT", use_container_width=True):
                log_operation(f"Front = {obj.front()}")
        with c5:
            st.button("CLEAR", use_container_width=True, on_click=_clear_queue_callback, args=(name,))
        input_error = st.session_state.pop("dsa_input_error", "")
        if input_error:
            st.error(input_error)
        st.markdown("### Live Visualization")
        r1, r2 = st.columns([1, 5])
        with r1:
            st.button(f"↺ Reset {name}", use_container_width=True, on_click=_reset_structure_callback, args=(name,))
        st.markdown('<div class="card">', unsafe_allow_html=True)
        if name == 'Circular Queue':
            render_circular_queue(obj)
        else:
            render_linear_queue(obj)
        st.markdown('</div>', unsafe_allow_html=True)
        st.caption(f"Rear: {obj.rear() if obj.rear() is not None else '—'}")
        show_activity()

    elif name == "Linked List":
        metric_cards([(obj.size(),"Current Size"),(obj.head.data if obj.head else "—","Head"),("0-based","Positioning")])
        c1, c2, c3, c4 = st.columns([2,1,1,1])
        with c1:
            st.text_input("Value", key="ll_value")
        with c2:
            st.number_input("Position", min_value=0, value=0, step=1, key="ll_position")
        with c3:
            st.selectbox("Insert mode", ["At End", "At Beginning", "At Position"], key="ll_insert_mode")
        with c4:
            st.write("")
            st.button("INSERT", type="primary", use_container_width=True, on_click=_insert_linked_list_callback)
        c1, c2, c3 = st.columns([2,1,1])
        with c1:
            st.text_input("Value to delete", key="ll_delete")
        with c2:
            if st.button("DELETE", use_container_width=True):
                try:
                    v = parse_value(st.session_state.get("ll_delete", "")); ok = obj.delete_by_value(v); log_operation(f"Deleted {v}" if ok else f"{v} not found.")
                except ValueError as e: st.error(str(e))
        with c3:
            st.button("CLEAR", use_container_width=True, on_click=_clear_linked_list_callback)
        input_error = st.session_state.pop("dsa_input_error", "")
        if input_error:
            st.error(input_error)
        st.markdown("### Live Visualization")
        r1, r2 = st.columns([1, 5])
        with r1:
            st.button("↺ Reset Linked List", use_container_width=True, on_click=_reset_structure_callback, args=(name,))
        st.markdown('<div class="card">', unsafe_allow_html=True); render_values(obj.display()); st.markdown('</div>', unsafe_allow_html=True)
        show_activity()

    else:
        metric_cards([(len(obj.inorder()),"Nodes"),(obj.root.data if obj.root else "—","Root"),("Unique","Values")])
        c1, c2, c3, c4 = st.columns([2,1,1,1])
        with c1:
            st.text_input("Value", key="bst_value")
        with c2:
            st.button("INSERT", type="primary", use_container_width=True, on_click=_bst_insert_callback)
        with c3:
            if st.button("DELETE", use_container_width=True):
                try:
                    v = parse_value(st.session_state.get("bst_value", "")); ok = obj.delete(v); log_operation(f"Deleted {v}" if ok else f"{v} not found.")
                except ValueError as e: st.error(str(e))
        with c4:
            if st.button("SEARCH", use_container_width=True):
                try:
                    v = parse_value(st.session_state.get("bst_value", "")); found = obj.search(v); log_operation(f"{v}: {'Found' if found else 'Not found'}")
                except ValueError as e: st.error(str(e))
        c1, c2 = st.columns([1,5])
        with c1:
            st.button("CLEAR", use_container_width=True, on_click=_clear_bst_callback)
        input_error = st.session_state.pop("dsa_input_error", "")
        if input_error:
            st.error(input_error)
        st.markdown("### Tree Visualization")
        render_bst(obj)
        t1, t2, t3 = st.columns(3)
        t1.info("Inorder: " + str(obj.inorder()))
        t2.info("Preorder: " + str(obj.preorder()))
        t3.info("Postorder: " + str(obj.postorder()))
        show_activity()

# -----------------------------------------------------------------------------
# Algorithms
# -----------------------------------------------------------------------------
def prepare_algorithm(name, raw_values, target):
    try:
        values = [int(x.strip()) for x in raw_values.split(",") if x.strip()]
        if not values: raise ValueError
    except ValueError:
        raise ValueError("Enter whole numbers separated by commas, e.g. 8, 3, 6, 1, 5.")
    steps = []
    arr = values.copy()
    if name == "Bubble Sort":
        steps.append((arr.copy(), None, "Starting array"))
        n = len(arr)
        for i in range(n):
            swapped = False
            for j in range(n-i-1):
                steps.append((arr.copy(), (j, j+1), f"Compare {arr[j]} and {arr[j+1]}"))
                if arr[j] > arr[j+1]:
                    arr[j], arr[j+1] = arr[j+1], arr[j]
                    swapped = True
                    steps.append((arr.copy(), (j, j+1), "Swap the two values"))
            if not swapped: break
        steps.append((arr.copy(), None, "Sorting complete"))
    else:
        try: target_i = int(target)
        except ValueError: raise ValueError("Target must be a whole number.")
        if name == "Binary Search":
            arr.sort(); low, high = 0, len(arr)-1
            while low <= high:
                mid = (low+high)//2
                steps.append((arr.copy(), (mid,), f"Check middle value {arr[mid]}"))
                if arr[mid] == target_i:
                    steps.append((arr.copy(), (mid,), f"Found {target_i} at index {mid}")); break
                if arr[mid] < target_i: low = mid+1
                else: high = mid-1
            else: steps.append((arr.copy(), None, f"{target_i} was not found"))
        else:
            found = False
            for i, value in enumerate(arr):
                steps.append((arr.copy(), (i,), f"Check index {i}: {value}"))
                if value == target_i:
                    steps.append((arr.copy(), (i,), f"Found {target_i} at index {i}")); found = True; break
            if not found: steps.append((arr.copy(), None, f"{target_i} was not found"))
    st.session_state.algo_values = arr if name == "Binary Search" else values
    st.session_state.algo_steps = steps
    st.session_state.algo_step_index = 0
    st.session_state.algo_prepared = True
    st.session_state.algo_message = f"Prepared {len(steps)} visualization steps."


def draw_algo_step():
    if not st.session_state.algo_steps:
        st.info("Prepare the algorithm first."); return
    idx = min(st.session_state.algo_step_index, len(st.session_state.algo_steps)-1)
    arr, highlighted, message = st.session_state.algo_steps[idx]
    st.markdown(f'<div class="info"><b>Step {idx+1}/{len(st.session_state.algo_steps)}</b> — {message}</div>', unsafe_allow_html=True)
    html = '<div style="text-align:center;padding:30px;white-space:nowrap;overflow:auto;">'
    for i, value in enumerate(arr):
        border = "#dc2626" if highlighted and i in highlighted else "#93c5fd"
        bg = "#fee2e2" if highlighted and i in highlighted else "#eff6ff"
        html += f'<span style="display:inline-grid;place-items:center;min-width:64px;height:58px;margin:5px;border:3px solid {border};border-radius:12px;background:{bg};color:#172554;font-weight:800;">{value}</span>'
    html += '</div>'
    st.markdown('<div class="card">'+html+'</div>', unsafe_allow_html=True)


def algorithms_page():
    names = ["Linear Search", "Binary Search", "Bubble Sort"]
    if st.session_state.algorithm not in names:
        st.session_state.algorithm = st.selectbox("Choose an algorithm", names)
    else:
        selected = st.selectbox("Choose an algorithm", names, index=names.index(st.session_state.algorithm))
        if selected != st.session_state.algorithm:
            st.session_state.algorithm = selected
            st.session_state.algo_prepared = False
            st.rerun()
    name = st.session_state.algorithm
    page_header(f"{name} Visualizer", "Prepare the operation, then move through each algorithmic step.", "Algorithms")
    c1, c2 = st.columns([3,1])
    with c1: raw = st.text_input("Input values", value="8, 3, 6, 1, 5", key="algo_input")
    with c2:
        target = st.text_input("Target (search only)", value="6", key="algo_target", disabled=(name == "Bubble Sort"))
    b1, b2, b3 = st.columns(3)
    with b1:
        if st.button("PREPARE", type="primary", use_container_width=True):
            try: prepare_algorithm(name, raw, target)
            except ValueError as e: st.error(str(e))
    with b2:
        if st.button("NEXT STEP", use_container_width=True) and st.session_state.algo_prepared:
            st.session_state.algo_step_index = min(st.session_state.algo_step_index + 1, len(st.session_state.algo_steps)-1)
    with b3:
        if st.button("RESET", use_container_width=True):
            st.session_state.algo_prepared = False; st.session_state.algo_steps=[]; st.session_state.algo_step_index=0
    if st.session_state.algo_prepared:
        draw_algo_step()
        progress = (st.session_state.algo_step_index + 1) / len(st.session_state.algo_steps)
        st.progress(progress)
        if st.session_state.algo_step_index == len(st.session_state.algo_steps)-1:
            st.success("Algorithm visualization completed.")
    st.markdown("### Complexity")
    complexity = {
        "Linear Search": ("Best: O(1)", "Average: O(n)", "Worst: O(n)", "Space: O(1)"),
        "Binary Search": ("Best: O(1)", "Average: O(log n)", "Worst: O(log n)", "Space: O(1)"),
        "Bubble Sort": ("Best: O(n)", "Average: O(n²)", "Worst: O(n²)", "Space: O(1)"),
    }[name]
    st.markdown('<div class="complexity">'+''.join(f'<span class="badge">{x}</span>' for x in complexity)+'</div>', unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Learning
# -----------------------------------------------------------------------------
def learning_page():
    topics = get_all_topics()
    topic = st.selectbox("Choose a topic", topics)
    item = get_topic(topic)
    if not item:
        st.warning("No content found for this topic."); return
    page_header(topic, "Learn the concept, applications and complexity before practicing it.", "Learning Centre")
    st.markdown(f'<div class="card"><div class="card-tag">Definition</div><h3>{item["definition"]}</h3></div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### How it works")
        for i, step in enumerate(item.get("working", []), 1): st.markdown(f"**{i}.** {step}")
    with c2:
        st.markdown("### Example")
        st.info(item.get("example", ""))
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("### Advantages")
        for x in item.get("advantages", []): st.markdown(f"- {x}")
    with c2:
        st.markdown("### Disadvantages")
        for x in item.get("disadvantages", []): st.markdown(f"- {x}")
    with c3:
        st.markdown("### Applications")
        for x in item.get("applications", []): st.markdown(f"- {x}")
    st.markdown("### Complexity")
    st.markdown('<div class="complexity">'+''.join(f'<span class="badge">{k}: {v}</span>' for k,v in item.get("complexity", {}).items())+'</div>', unsafe_allow_html=True)
    a, b, c = st.columns(3)
    with a:
        if st.button("✓ Mark Topic Complete", type="primary", use_container_width=True):
            mark_topic_complete(topic); st.success("Topic marked complete.")
    with b:
        st.link_button("▶ Find Tutorial Video", video_search_url(topic), use_container_width=True)
    with c:
        if st.button("📝 Take Topic Quiz", use_container_width=True):
            st.session_state.quiz_topic = topic; st.session_state.quiz_index=0; st.session_state.quiz_score=0; st.session_state.quiz_answered=False; st.session_state.quiz_feedback=""; st.session_state.quiz_saved=False; st.session_state.page="Quiz"; st.rerun()

# -----------------------------------------------------------------------------
# Quiz
# -----------------------------------------------------------------------------
def quiz_page():
    topics = get_all_topics()
    if st.session_state.quiz_topic is None:
        page_header("Interactive Quiz", "Test your understanding topic by topic.", "Quiz")
        topic = st.selectbox("Choose a quiz topic", topics)
        qs = get_questions(topic)
        st.info(f"{len(qs)} question(s) available for this topic.")
        if st.button("START QUIZ", type="primary"):
            st.session_state.quiz_topic=topic; st.session_state.quiz_index=0; st.session_state.quiz_score=0; st.session_state.quiz_answered=False; st.session_state.quiz_feedback=""; st.session_state.quiz_saved=False; st.rerun()
        return
    topic = st.session_state.quiz_topic; questions = get_questions(topic)
    if not questions:
        st.warning("No questions found."); return
    idx = st.session_state.quiz_index
    if idx >= len(questions):
        if not st.session_state.quiz_saved:
            save_quiz_result(topic, st.session_state.quiz_score, len(questions))
            st.session_state.quiz_saved = True
        percentage = round((st.session_state.quiz_score / len(questions)) * 100) if questions else 0
        st.markdown(f'<div class="card"><div class="card-tag">Quiz Complete</div><h3>{st.session_state.quiz_score}/{len(questions)} correct • {percentage}%</h3><p>Your result has been saved to Quiz History.</p></div>', unsafe_allow_html=True)
        if st.button("Take Another Quiz", type="primary"):
            st.session_state.quiz_topic = None
            st.session_state.quiz_index = 0
            st.session_state.quiz_score = 0
            st.session_state.quiz_answered = False
            st.session_state.quiz_feedback = ""
            st.session_state.quiz_saved = False
            st.rerun()
        return
    q = questions[idx]
    page_header(f"{topic} Quiz", f"Question {idx+1} of {len(questions)}", "Quiz")
    st.markdown(f'<div class="card"><h3>{q["question"]}</h3></div>', unsafe_allow_html=True)
    choice = st.radio("Choose one answer", q["options"], index=None, key=f"quiz_choice_{topic}_{idx}")
    if not st.session_state.quiz_answered:
        if st.button("CHECK ANSWER", type="primary"):
            if choice is None: st.warning("Please select an answer.")
            else:
                selected = q["options"].index(choice); result = check_answer(q, selected)
                st.session_state.quiz_answered = True
                if result["correct"]: st.session_state.quiz_score += 1; st.session_state.quiz_feedback = "Correct!"
                else: st.session_state.quiz_feedback = f"Not quite. Correct answer: {q['options'][result['correct_index']]}"
                st.rerun()
    else:
        if st.session_state.quiz_feedback == "Correct!": st.success(st.session_state.quiz_feedback)
        else: st.error(st.session_state.quiz_feedback)
        st.info(q.get("explanation", ""))
        if st.button("NEXT QUESTION", type="primary"):
            st.session_state.quiz_index += 1; st.session_state.quiz_answered=False; st.session_state.quiz_feedback=""; st.rerun()
    st.progress((idx + (1 if st.session_state.quiz_answered else 0)) / len(questions))
    st.caption(f"Current score: {st.session_state.quiz_score}")

# -----------------------------------------------------------------------------
# Challenges / Notes / Progress / Comparison
# -----------------------------------------------------------------------------
def challenges_page():
    """Show challenges from the original JSON, which is stored as a list."""
    data = load_json("challenges.json", [])
    page_header("Mini Challenges", "Practice the ideas after learning them.", "Challenges")
    topics = get_all_topics()
    topic = st.selectbox("Topic", topics)

    if isinstance(data, list):
        items = [item for item in data if isinstance(item, dict) and item.get("topic") == topic]
    elif isinstance(data, dict):
        challenge = data.get(topic, [])
        items = challenge if isinstance(challenge, list) else ([challenge] if challenge else [])
    else:
        items = []

    if not items:
        st.info("No challenge found for this topic.")
        return

    for i, item in enumerate(items, 1):
        if isinstance(item, dict):
            title = item.get("title", "Practice Challenge")
            difficulty = item.get("difficulty", "Practice")
            task = item.get("task", item.get("description", item.get("question", "")))
            st.markdown(
                f'<div class="card"><div class="card-tag">Challenge {i} · {difficulty}</div>'
                f'<h3>{title}</h3><p>{task}</p></div>',
                unsafe_allow_html=True,
            )
            if item.get("hint"):
                with st.expander("Show hint"):
                    st.write(item["hint"])
        else:
            st.markdown(f'<div class="card"><h3>Challenge {i}</h3><p>{item}</p></div>', unsafe_allow_html=True)


def notes_page():
    page_header("My Notes", "Save your own revision notes while learning.", "Notes")
    topics = get_all_topics()
    c1, c2 = st.columns([1,2])
    with c1: topic = st.selectbox("Topic", topics)
    with c2: title = st.text_input("Note title")
    body = st.text_area("Note", height=160, placeholder="Write your important points here...")
    if st.button("SAVE NOTE", type="primary"):
        if not title.strip() or not body.strip(): st.warning("Enter both a title and note body.")
        else: add_note(topic, title.strip(), body.strip()); st.success("Note saved.")
    st.markdown("### Saved Notes")
    notes = get_notes()
    if not notes: st.info("No notes saved yet."); return
    for note in reversed(notes):
        with st.expander(f"{note.get('title','Untitled')}  ·  {note.get('topic','')}"):
            st.write(note.get("body", ""))
            if st.button("Delete", key=f"delete_note_{note.get('id')}"):
                delete_note(note.get("id")); st.rerun()


def progress_page():
    p = get_progress()
    page_header("Your Progress", "A quick view of your learning and quiz activity.", "Progress")
    metric_cards([(f"{p['completed_count']}/{p['total_topics']}","Topics Completed"),(p['quiz_attempts'],"Quiz Attempts"),(p['questions_answered'],"Questions Answered"),(f"{p['best_quiz_percentage']}%","Best Quiz Score")])
    st.markdown("### Completed Topics")
    if p["completed_topics"]:
        for topic in p["completed_topics"]: st.markdown(f"- ✓ {topic}")
    else: st.info("No topics marked complete yet.")
    st.markdown("### Quiz History")
    history = get_quiz_history()
    if history:
        st.dataframe(history, use_container_width=True, hide_index=True)
    else: st.info("No quiz attempts yet.")


def comparison_page():
    page_header("DSA Comparison", "Compare the learning topics using the project’s stored comparison data.", "Comparison")
    data = load_json("learning_content.json", {})
    rows = []
    for topic, item in data.items():
        comp = item.get("complexity", {})
        rows.append({"Topic": topic, **comp, "Applications": ", ".join(item.get("applications", []))})
    if rows: st.dataframe(rows, use_container_width=True, hide_index=True)

# -----------------------------------------------------------------------------
# Router
# -----------------------------------------------------------------------------
page = st.session_state.page
if page == "Dashboard": dashboard()
elif page == "DSA Visualizer": structure_page()
elif page == "Algorithms": algorithms_page()
elif page == "Learning Centre": learning_page()
elif page == "Quiz": quiz_page()
elif page == "Challenges": challenges_page()
elif page == "My Notes": notes_page()
elif page == "Progress": progress_page()
elif page == "Comparison": comparison_page()
else: dashboard()

st.markdown('<div class="footer">SITARU • Data Structures & Algorithms Learning Studio • Built with Python + Streamlit</div>', unsafe_allow_html=True)
