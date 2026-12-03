import csv

wanted = [("v2_strict", "3"), ("v1_weak", "13"), ("v1_weak", "6"), ("v1_weak", "12")]

with open("results_judged.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if (row["prompt"], row["id"]) in wanted:
            print(f"{row['prompt']} | case {row['id']} | judge label {row['judge_label']}")
            print(f"Q: {row['question']}")
            print(f"A: {row['answer']}\n")