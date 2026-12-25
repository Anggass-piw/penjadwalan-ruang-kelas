"""Ekspor jadwal kuliah ke CSV dan tampilan ringkas."""
from pathlib import Path
import pandas as pd
from graph_coloring import load_data, assign_slots, assign_rooms
from conflict_checker import verify

ROOT = Path(__file__).resolve().parents[1]


def build_timetable():
    courses, rooms, lecturers = load_data()
    slots, coloring, G = assign_slots(courses)
    room_map = assign_rooms(courses, slots, rooms)
    check = verify(courses, slots, room_map, rooms)
    df = courses.copy()
    df["slot"] = df.index.map(slots); df["room"] = df.index.map(room_map)
    df = df.merge(lecturers[["lecturer_id", "name"]].rename(columns={"name": "lecturer"}), on="lecturer_id")
    return df, check


if __name__ == "__main__":
    df, check = build_timetable()
    out = ROOT / "jadwal_kuliah.csv"; df.to_csv(out, index=False)
    print("valid:", check["valid"], "| masalah:", len(check["issues"]))
    for i in check["issues"]:
        print(" -", i)
    order = {slot: k for k, slot in enumerate(sorted(df["slot"].unique()))}
    print(df.sort_values("slot")[["course", "lecturer", "students", "room", "slot"]].head(12).to_string(index=False))
    print("jadwal:", out)
