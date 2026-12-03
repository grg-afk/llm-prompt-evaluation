import csv

with open("results_judged.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["prompt"] == "v1_weak" and row["id"] in ("7", "6"):
            print(f"case {row['id']} | judge label {row['judge_label']}")
            print(f"Q: {row['question']}")
            print(f"A: {row['answer']}\n")