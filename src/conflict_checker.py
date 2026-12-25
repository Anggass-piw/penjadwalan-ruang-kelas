"""Pemeriksaan bentrok jadwal: dosen, ruang, kapasitas, dan slot."""
import pandas as pd


def check_conflicts(courses, slots, room_map):
    df = courses.copy()
    df["slot"] = df.index.map(slots); df["room"] = df.index.map(room_map)
    issues = []
    for col, label in ((["slot", "lecturer_id"], "bentrok dosen pada slot yang sama"),
                       (["slot", "room"], "bentrok ruang pada slot yang sama")):
        dup = df[df.duplicated(subset=col, keep=False)]
        for _, r in dup.iterrows():
            issues.append({"issue": label, "course": r["course"], "detail": f"{col}={r[col[0]]}, {r[col[1]]}"})
    cap = df.merge(rooms_lookup(df), on="room") if False else None
    return df, issues


def rooms_lookup(df):
    return None


def verify(courses, slots, room_map, rooms):
    df = courses.copy(); df["slot"] = df.index.map(slots); df["room"] = df.index.map(room_map)
    issues = []
    for col, label in ((["slot", "lecturer_id"], "bentrok dosen"),
                       (["slot", "room"], "bentrok ruang")):
        dup = df[df.duplicated(subset=col, keep=False)]
        for _, r in dup.iterrows():
            issues.append(f"{label}: {r['course']} ({r[col[0]]}, {r[col[1]]})")
    merged = df.merge(rooms, left_on="room", right_on="room_id")
    for _, r in merged[merged["students"] > merged["capacity"]].iterrows():
        issues.append(f"kapasitas kurang: {r['course']} ({r['students']} > {r['capacity']})")
    used_slots = df["slot"].isin([f"{d}-{s}" for d in ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"] for s in ["07:30", "10:00", "13:00", "15:30"]])
    if not used_slots.all():
        issues.append("ada slot tidak valid")
    return {"valid": len(issues) == 0, "issues": issues, "schedule": df}
