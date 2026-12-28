"""Validate the canonical atlas and optionally export editorial work queues."""
import argparse
import csv
import json
import re
from collections import defaultdict
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

TEXT = {"type": "string", "pattern": r"\S"}
NUMBER = {"type": "integer", "minimum": 0}


def record(required, **optional):
    return {"type": "object", "required": list(required),
            "properties": required | optional}


def many(item, minimum=0):
    return {"type": "array", "items": item, "minItems": minimum}


def mapping(item):
    return {"type": "object", "additionalProperties": item}


STAGES = ["Draft", "Source checked", "Content reviewed", "Bilingual reviewed",
          "Verified", "Needs revision"]
CONCEPT = record(dict(
    id=TEXT, name=TEXT, definition=TEXT, area=NUMBER, topic=TEXT,
    aliases=many(TEXT), references=many(TEXT),
    review={"enum": STAGES}, kind={"enum": ["Concept", "Theory", "Study", "Assessment"]},
    level={"enum": ["Beginner", "Intermediate", "Advanced"]}),
    edition=TEXT, attribution=TEXT, example=TEXT, detail={"type": "object"},
    reviewNote=record(dict(reviewer=TEXT, scope=TEXT, limitations=TEXT,
                           date={"type": "string", "format": "date"})))
SCHEMA = record(dict(
    concepts=many(CONCEPT, 1),
    taxonomy=record(dict(domains=many(TEXT, 1),
                         areas=mapping(record(dict(name=TEXT, domain=NUMBER, readings=many(TEXT)))),
                         topics=mapping(record(dict(name=TEXT, area=NUMBER))))),
    references=mapping(record(dict(title=TEXT, check=TEXT,
                                   url={"type": "string", "format": "uri", "pattern": "^https://"}))),
    relationships=many(record(dict(source=TEXT, target=TEXT, type=TEXT, explanation=TEXT))),
    questions=many(record(dict(answer=TEXT, prompt=TEXT, why=TEXT, level=TEXT,
                               distractors=many(TEXT, 3)))),
    zhReviews=mapping(record(dict(reviewer=TEXT, date={"type": "string", "format": "date"},
                                  english=TEXT, chinese=TEXT, scope=TEXT))),
    zh=mapping(TEXT), mesh=mapping(record(dict(ui=TEXT, heading=TEXT)))))
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique_object(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "Repeated JSON property")
    return obj


def load():
    html = Path(__file__).with_name("index.html").read_text(encoding="utf8")
    data, = re.findall(r'<script id="content" type="application/json">(.*?)</script>', html, re.S)
    return json.loads(data, object_pairs_hook=unique_object)


def normal(text):
    return re.sub(r'[\W_]', '', text.casefold().replace('behaviour', 'behavior'))


def validate(data):
    VALIDATOR.validate(data)
    tax = data["taxonomy"]
    areas, topics = tax["areas"], tax["topics"]
    refs = data["references"]
    concepts = data["concepts"]
    ids = {x["id"] for x in concepts}
    require(len(ids) == len(concepts), "Duplicate ID")
    require(data["zh"].keys() == ids, "Incomplete Chinese coverage")
    require(data["zhReviews"].keys() <= ids, "Unknown translation review")
    for key in ("zh", "mesh"):
        require(data[key].keys() <= ids, f"Unknown {key} key")
    for key, area in areas.items():
        require(area["domain"] < len(tax["domains"]) and set(area["readings"]) <= refs.keys(),
                f"Invalid domain or reading in {key}")
    for key, topic in topics.items():
        require(str(topic["area"]) in areas, f"Unknown area in {key}")
    names, definitions = {}, set()
    for x in concepts:
        key = x["id"]
        require(topics.get(x["topic"], {}).get("area") == x["area"], f"Topic mismatch {key}")
        for term in [x["name"], *x["aliases"]]:
            require(names.setdefault(normal(term), key) == key, f"Name collision {term}")
        definition = normal(x["definition"])
        require(definition not in definitions, f"Repeated definition {key}")
        definitions.add(definition)
        readings = x["references"]
        require(len(set(readings)) == len(readings) and set(readings) <= refs.keys(),
                f"Invalid references {key}")
        translation = data["zh"][key]
        require(re.search(r"[一-鿿]", translation), f"Missing Chinese text {key}")
        note = data["zhReviews"].get(key)
        if note:
            require(note["english"] == x["definition"] and note["chinese"] == translation,
                    f"Stale translation review {key}")
        if x["review"] != "Draft":
            require("reviewNote" in x, f"Missing review record {key}")
            if x["review"] != "Needs revision":
                require(readings and not any('unverified' in refs[r]['check'] for r in readings),
                        f"Evidence pending {key}")
            if x["review"] in ("Bilingual reviewed", "Verified"):
                require(note, f"Missing translation review {key}")
    edges = set()
    for r in data["relationships"]:
        pair = r["source"], r["target"]
        require(set(pair) <= ids and len(set(pair)) == 2 and pair not in edges,
                f"Invalid relationship {pair}")
        edges.add(pair)
    for q in data["questions"]:
        choices = {q["answer"], *q["distractors"]}
        require(len(choices) == 4 and len(q["distractors"]) == 3 and choices <= ids,
                f"Invalid choices for {q['answer']}")
    return {key for pair in edges for key in pair}


def candidates(concepts):
    # Shortlisted lexical overlaps require human judgement before merging.
    buckets = defaultdict(list)
    for x in concepts:
        for term in [x["name"], *x["aliases"]]:
            words = frozenset(re.findall(r'\w+', term.casefold())) - {"of", "the", "in", "and"}
            for word in words:
                buckets[word].append((words, x["id"]))
    pairs = set()
    for rows in buckets.values():
        for i, (a, left) in enumerate(rows):
            for b, right in rows[:i]:
                if left != right and len(a & b) / len(a | b) >= 2/3:
                    pairs.add(tuple(sorted((left, right))))
    return sorted(pairs)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--export", type=Path, help="New directory for review CSVs")
    args = parser.parse_args()
    data = load()
    linked = validate(data)
    rows = []
    for x in data["concepts"]:
        key = x["id"]
        area = data["taxonomy"]["areas"][str(x["area"])]
        clinical = area["domain"] == 2 or x["area"] == 47
        pending = not x["references"] or any("unverified" in data["references"][r]["check"]
                                             for r in x["references"])
        rows.append((int(clinical), int(pending), int(key not in linked),
                     int(key not in data["zh"]), key, x["review"], ' '.join(x['references'])))
    pairs = candidates(data["concepts"])
    print(f"{len(rows)} concepts, {len(linked)} linked, {len(data['zh'])} Chinese records,"
          f" {sum(r[1] for r in rows)} awaiting evidence, {len(pairs)} potential overlaps")
    if args.export:
        args.export.mkdir()
        for name, header, body in [
            ("queue", "clinical evidence_pending unlinked missing_zh id review readings", sorted(rows, reverse=True)),
            ("overlaps", "first second", pairs)
        ]:
            with (args.export / (name + ".csv")).open("w", newline="", encoding="utf8") as f:
                writer = csv.writer(f)
                writer.writerow(header.split())
                writer.writerows(body)


if __name__ == "__main__":
    main()
