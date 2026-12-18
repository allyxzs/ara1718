"""Mobility routine planner: by joint and by sport. Pure stdlib, deterministic."""
from __future__ import annotations

DRILLS = {
    "ankles": [
        ("Knee-to-wall rocks", "Heel stays down; knee tracks over the toes"),
        ("Calf stretch, straight knee", "Hips square, press the heel long"),
        ("Calf stretch, bent knee", "Sink gently; this is the deep soleus"),
    ],
    "hips": [
        ("90/90 hip switches", "Tall chest, rotate from the hips, not the knees"),
        ("Half-kneeling hip-flexor stretch", "Tuck the tailbone, squeeze the back glute"),
        ("Pigeon pose, supported", "Square the hips; use a cushion under the hip"),
    ],
    "thoracic": [
        ("Open books", "Knees stacked; follow the hand with your eyes"),
        ("Cat-cow, slow", "One vertebra at a time, exhale into the round"),
        ("Thread the needle", "Reach long under the body, breathe into the ribs"),
    ],
    "shoulders": [
        ("Wall slides", "Ribs down; slide only as high as stays smooth"),
        ("Cross-body stretch", "Shoulder down away from the ear"),
        ("Doorway chest stretch", "Step through gently; no tingling allowed"),
    ],
    "wrists": [
        ("Wrist rocks, palms down", "Shift weight slowly, fingers spread"),
        ("Prayer stretch", "Palms together, lower until a mild stretch"),
        ("Reverse prayer / back-of-hand stretch", "Gentle pressure only"),
    ],
    "neck": [
        ("Chin tucks", "Make a double chin; lengthen the back of the neck"),
        ("Ear-to-shoulder stretch", "Shoulder heavy; no pulling with the hand"),
        ("Levator scapulae stretch", "Nose toward the armpit, breathe slowly"),
    ],
}
ORDER = ["ankles", "hips", "thoracic", "shoulders", "wrists", "neck"]
SPORT_JOINTS = {
    "running": ["ankles", "hips", "thoracic"],
    "cycling": ["hips", "thoracic", "neck"],
    "swimming": ["shoulders", "thoracic", "ankles"],
    "strength": ["hips", "shoulders", "wrists"],
    "desk": ["neck", "thoracic", "hips"],
}


def plan_routine(data=None):
    data = data or {}
    sport = data.get("sport", "running")
    minutes = data.get("minutes", 15)
    stiffness = data.get("stiffness", 5)
    joints = data.get("joints") or []
    if sport not in SPORT_JOINTS:
        raise ValueError("sport must be running, cycling, swimming, strength or desk")
    if not isinstance(minutes, (int, float)) or not 5 <= minutes <= 45:
        raise ValueError("minutes must be between 5 and 45")
    if not isinstance(stiffness, (int, float)) or not 1 <= stiffness <= 10:
        raise ValueError("stiffness must be between 1 and 10")
    unknown = [j for j in joints if j not in DRILLS]
    if unknown:
        raise ValueError("unknown joints: " + ", ".join(unknown))
    if not joints:
        joints = list(SPORT_JOINTS[sport])
    joints = [j for j in ORDER if j in joints]
    per_joint = 3 if stiffness >= 7 else 2
    chosen = [(j, name, cue) for j in joints for name, cue in DRILLS[j][:per_joint]]
    total_seconds = int(minutes * 60)
    each = max(30, min(180, total_seconds // len(chosen)))
    drills = [{"joint": j, "drill": name, "seconds": each, "cue": cue}
              for j, name, cue in chosen]
    actual = sum(d["seconds"] for d in drills)
    return {
        "agent": "ara1718", "sport": sport, "joints": joints,
        "totalMinutes": round(actual / 60, 1), "drills": drills,
        "breathing": "Exhale slowly as you ease into end range; never bounce or force. "
                     "A mild stretch (3-4/10) held calmly beats a heroic one.",
        "caution": "General mobility education only, not medical advice. Stop for sharp, "
                   "pinching or radiating pain and seek a qualified professional.",
    }


def demo_result():
    return plan_routine({"sport": "running", "minutes": 15, "stiffness": 6,
                         "joints": ["ankles", "hips", "thoracic"]})


def grafico_svg():
    demo = demo_result()
    per_joint = {}
    for d in demo["drills"]:
        per_joint[d["joint"]] = per_joint.get(d["joint"], 0) + d["seconds"]
    bars = list(per_joint.items())
    maxv = max(v for _, v in bars)
    W, H, base, top = 880, 420, 350, 70
    bw = 720 // len(bars)
    rects = []
    for i, (label, v) in enumerate(bars):
        h = round(v / maxv * (base - top))
        x = 90 + i * bw
        rects.append(f'<rect x="{x}" y="{base-h}" width="{bw-18}" height="{h}" rx="10" '
                     f'fill="#22d3ee" opacity="{0.45 + 0.55*(i+1)/len(bars):.2f}"/>')
        rects.append(f'<text x="{x+(bw-18)//2}" y="{base-h-10}" text-anchor="middle" '
                     f'fill="#e5edf7" font-size="19" font-weight="700">{v}s</text>')
        rects.append(f'<text x="{x+(bw-18)//2}" y="{base+28}" text-anchor="middle" '
                     f'fill="#a8b8cc" font-size="15">{label}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 420">'
            '<rect width="880" height="420" rx="24" fill="#0b1220"/>'
            '<text x="48" y="46" fill="#e5edf7" font-size="25" font-weight="800">'
            'ARA 1718 · demo seconds per joint</text>'
            f'<line x1="70" y1="{base}" x2="830" y2="{base}" stroke="#334155" stroke-width="3"/>'
            + "".join(rects) + "</svg>\n")
