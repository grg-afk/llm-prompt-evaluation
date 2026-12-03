import csv

with open("results_judged.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["prompt"] == "v2_strict" and row["id"] in ("4", "7", "10", "12"):
            print(f"case {row['id']} | judge {row['judge_verdict']}")
            print(f"A: {row['answer']}")
            print(f"Judge reason: {row['judge_reason']}\n")