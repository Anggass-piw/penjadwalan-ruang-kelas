"""Penjadwalan kuliah dengan pewarnaan graf (DSATUR): warna = slot waktu."""
from pathlib import Path
import networkx as nx
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SLOTS = [f"{d}-{s}" for d in ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"] for s in ["07:30", "10:00", "13:00", "15:30"]]


def load_data():
    courses = pd.read_csv(ROOT / "data/courses.csv")
    rooms = pd.read_csv(ROOT / "data/rooms.csv")
    lecturers = pd.read_csv(ROOT / "data/lecturers.csv")
    return courses, rooms, lecturers


def build_conflict_graph(courses):
    G = nx.Graph()
    for i, r in courses.iterrows():
        G.add_node(i, **r.to_dict())
    for i in G.nodes:
        for j in G.nodes:
            if i >= j:
                continue
            a, b = G.nodes[i], G.nodes[j]
            if a["lecturer_id"] == b["lecturer_id"]:
                G.add_edge(i, j, reason="dosen sama")
            elif a["program"] == b["program"] and a["semester"] == b["semester"] and a["compulsory"] == 1 and b["compulsory"] == 1:
                G.add_edge(i, j, reason="kelas wajib satu angkatan")
    return G


def assign_slots(courses, G=None, max_rooms=5):
    """DSATUR dengan kapasitas ruang: tiap warna (slot) maksimal sejumlah ruang tersedia."""
    from collections import Counter
    G = G or build_conflict_graph(courses)
    coloring = {}
    uncolored = set(G.nodes)
    while uncolored:
        node = max(uncolored, key=lambda n: (len({coloring[m] for m in G.neighbors(n) if m in coloring}), G.degree(n)))
        neighbor_colors = {coloring[m] for m in G.neighbors(node) if m in coloring}
        sizes = Counter(coloring.values())
        color = 0
        while color in neighbor_colors or sizes.get(color, 0) >= max_rooms:
            color += 1
        coloring[node] = color
        uncolored.remove(node)
    slots = {node: SLOTS[color] for node, color in coloring.items()}
    return slots, coloring, G


def assign_rooms(courses, slots, rooms):
    """Untuk tiap slot, urutkan kelas menurut jumlah mahasiswa lalu beri ruang yang cukup."""
    out = {}
    df = courses.copy(); df["slot"] = df.index.map(slots)
    for slot, group in df.groupby("slot"):
        available = rooms.sort_values("capacity", ascending=False).to_dict("records")
        used = set()
        for i, course in group.sort_values("students", ascending=False).iterrows():
            picked = None
            for room in available:
                if room["capacity"] >= course["students"] and room["room_id"] not in used:
                    picked = room; break
            if picked is None:
                raise ValueError(f"ruang tidak cukup untuk {course['course']} di slot {slot}")
            out[i] = picked["room_id"]; used.add(picked["room_id"])
    return out


if __name__ == "__main__":
    courses, rooms, lecturers = load_data()
    slots, coloring, G = assign_slots(courses)
    print("jumlah kelas:", len(courses), "| konflik:", G.number_of_edges(), "| slot terpakai:", max(coloring.values()) + 1)
