import csv

with open("results.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["id"] in ("9", "10", "12", "14"):
            print(f"{row['prompt']} | case {row['id']} | {row['result']}")
            print(f"Q: {row['question']}")
            print(f"A: {row['answer']}\n")