"""The invented example of Chapter 4: concepts for the survey aircraft of Chapter 1.

Everything here is invented for these notes: the rows and options of the morphological
chart, the five concepts, the criteria, their importance, and every judgment in the two
matrices. The survey aircraft is not the aircraft of the RFP, and nothing here is a
recommendation for it.

The page modules import this file; it draws nothing. Run it directly to print the tables of
pages 4.1 and 4.3 as Markdown and HTML, ready to paste:

    python3 -B scripts/chapter_4/example.py
"""
import math

# ---------------------------------------------------------------- the morphological chart
# (function, [options]); the order of the rows is the order of the chart on page 4.1
CHART = [
    ("Produce lift", "Wing position", ["High", "Mid", "Low"]),
    ("Hold the parts together", "Fuselage layout", ["Single fuselage", "Pod and boom", "Twin boom", "None (flying wing)"]),
    ("Keep the aircraft stable", "Tail", ["Conventional", "T-tail", "V-tail", "H-tail", "None (elevons)"]),
    ("Produce thrust", "Propeller position", ["Tractor on the nose", "Pusher behind the wing", "Two tractors on the wing"]),
    ("Take off and land", "Landing gear", ["Tricycle", "Tail-dragger", "None (hand launch)"]),
    ("Take the pictures", "Camera position", ["In the nose", "In the belly", "In a pod under the wing"]),
]
N_COMBINATIONS = math.prod(len(r[2]) for r in CHART)

# one option per row, in the order of CHART
CONCEPTS = {
    "A": ("Tractor", ["High", "Single fuselage", "Conventional", "Tractor on the nose", "Tail-dragger", "In the belly"]),
    "B": ("Pod and boom", ["High", "Pod and boom", "V-tail", "Pusher behind the wing", "Tricycle", "In the nose"]),
    "C": ("Twin boom", ["High", "Twin boom", "H-tail", "Pusher behind the wing", "Tricycle", "In the nose"]),
    "D": ("Flying wing", ["Mid", "None (flying wing)", "None (elevons)", "Pusher behind the wing", "None (hand launch)", "In the belly"]),
}
for _k, (_n, _picks) in CONCEPTS.items():
    assert len(_picks) == len(CHART), _k
    for _p, _row in zip(_picks, CHART):
        assert _p in _row[2], f"concept {_k}: {_p!r} is not an option of the row {_row[1]!r}"
# the combined concept that the first run of the Pugh matrix produces (page 4.3)
HYBRID = ("E", "Pylon tractor")

# ---------------------------------------------------------------- the criteria
# key, name, the need of page 1.2 it serves, importance 0 to 10
CRITERIA = [
    ("camera", "Camera lens protected from dirt", "Pictures that show a crop problem", 9),
    ("ready", "Few joints to assemble", "Ready to fly in a few minutes", 6),
    ("packed", "Short packed length", "Taken to the field by one person", 5),
    ("track", "Rolls straight on the track", "Fly from the farm tracks", 8),
    ("noise", "Low propeller noise", "Quiet over the houses", 4),
    ("build", "Simple to build and repair", "Each flight costs little", 7),
]
I_SCALE = (0, 10)                # the importance scale
KEYS = [c[0] for c in CRITERIA]
assert all(I_SCALE[0] <= c[3] <= I_SCALE[1] for c in CRITERIA)
IMPORTANCE = {c[0]: c[3] for c in CRITERIA}
I_SUM = sum(IMPORTANCE.values())
WEIGHT = {k: v / I_SUM for k, v in IMPORTANCE.items()}

# ---------------------------------------------------------------- the Pugh matrix
# Each run: the datum and, for every other concept, one sign per criterion in the order of KEYS.
PUGH = [
    dict(datum="B", cols={"A": "-+--++", "C": "S-SSS-"}),
    dict(datum="A", cols={"B": "+-++--", "C": "+-++--", "E": "+-++S-"}),
]
_FLIP = {"+": "-", "-": "+", "S": "S"}
# B against A is the mirror of A against B
assert PUGH[1]["cols"]["B"] == "".join(_FLIP[c] for c in PUGH[0]["cols"]["A"])
# C against A follows from C against B and B against A wherever one of the two is S
for _cb, _ba, _ca in zip(PUGH[0]["cols"]["C"], PUGH[1]["cols"]["B"], PUGH[1]["cols"]["C"]):
    assert _ca == (_ba if _cb == "S" else _cb if _ba in ("S", _cb) else _ca), (_cb, _ba, _ca)


def pugh_sums(col):
    """Counts of +, S and - in one column of a Pugh matrix."""
    return col.count("+"), col.count("S"), col.count("-")


for _run in PUGH:
    for _c, _col in _run["cols"].items():
        assert len(_col) == len(KEYS) and set(_col) <= set("+S-"), (_c, _col)
        assert sum(pugh_sums(_col)) == len(KEYS), "the three sums of a column add up to the number of criteria"

# ---------------------------------------------------------------- the weighted decision matrix
SCALE = (1, 5)
SCORES = {                       # 1 (poor) to 5 (excellent), in the order of KEYS
    "A": [2, 5, 2, 2, 5, 5],
    "B": [5, 4, 4, 4, 2, 4],
    "E": [5, 4, 4, 4, 5, 2],
}
FINALISTS = list(SCORES)


def total(concept, importance=None):
    """Weighted score of a concept: sum of weight x score, the weights adding up to one."""
    imp = importance or IMPORTANCE
    return sum(imp[k] * s for k, s in zip(KEYS, SCORES[concept])) / sum(imp.values())


TOTAL = {c: total(c) for c in FINALISTS}
RANKED = sorted(FINALISTS, key=lambda c: -TOTAL[c])
WINNER, SECOND = RANKED[0], RANKED[1]

# the scores agree with the signs of the second run (datum A): + higher, - lower, S the same score
_sA = dict(zip(KEYS, SCORES["A"]))
for _c in ("B", "E"):
    for _k, _sign, _s in zip(KEYS, PUGH[1]["cols"][_c], SCORES[_c]):
        _d = _s - _sA[_k]
        assert (_sign == "+" and _d > 0) or (_sign == "-" and _d < 0) or (_sign == "S" and _d == 0), (_c, _k)
# a concept that scores s on every criterion totals s
assert abs(sum(WEIGHT.values()) - 1.0) < 1e-12

# ---------------------------------------------------------------- sensitivity to one importance
VARIED = "build"


def total_with(concept, value, key=VARIED):
    """Weighted score of a concept when the importance of one criterion is `value`."""
    imp = dict(IMPORTANCE)
    imp[key] = value
    return total(concept, imp)


def tie_importance(c1, c2, key=VARIED):
    """Importance of `key` at which two concepts have the same weighted score, or None."""
    i = KEYS.index(key)
    rest1 = sum(IMPORTANCE[k] * s for k, s in zip(KEYS, SCORES[c1]) if k != key)
    rest2 = sum(IMPORTANCE[k] * s for k, s in zip(KEYS, SCORES[c2]) if k != key)
    ds = SCORES[c1][i] - SCORES[c2][i]
    return None if ds == 0 else (rest2 - rest1) / ds


TIE = tie_importance(WINNER, SECOND)
assert TIE is not None and I_SCALE[0] < TIE <= I_SCALE[1], "the two leading concepts tie inside the importance scale"
assert TIE == int(TIE) and abs(TIE - IMPORTANCE[VARIED]) == 1, "one point of importance away from the value used"
assert abs(total_with(WINNER, TIE) - total_with(SECOND, TIE)) < 1e-12


if __name__ == "__main__":
    print(f"combinations: {N_COMBINATIONS}; importance sum {I_SUM}")
    print("\n| Function | Row | " + " | ".join(f"Option {i + 1}" for i in range(5)) + " |")
    for f, r, opts in CHART:
        print(f"| {f} | {r} | " + " | ".join(opts + [""] * (5 - len(opts))) + " |")
    print("\n| Concept | " + " | ".join(r[1] for r in CHART) + " |")
    for k, (n, picks) in CONCEPTS.items():
        print(f"| {k}, {n} | " + " | ".join(picks) + " |")
    for run in PUGH:
        print(f"\ndatum {run['datum']}")
        for i, c in enumerate(CRITERIA):
            print(f"  {c[1]:34s} " + "  ".join(col[i] for col in run["cols"].values()))
        for c, col in run["cols"].items():
            print(f"  {c}: +{pugh_sums(col)[0]} S{pugh_sums(col)[1]} -{pugh_sums(col)[2]}")
    print()
    for i, c in enumerate(CRITERIA):
        print(f"| {c[1]} | {c[3]} | {WEIGHT[c[0]]:.3f} | " + " | ".join(str(SCORES[f][i]) for f in FINALISTS) + " |")
    print("totals", {c: round(TOTAL[c], 4) for c in FINALISTS}, "ranked", RANKED, "tie at", TIE)
    print("sum x score", {c: sum(IMPORTANCE[k] * s for k, s in zip(KEYS, SCORES[c])) for c in FINALISTS})
