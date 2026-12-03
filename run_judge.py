import csv
import json
import ollama

JUDGE_PROMPT = """You classify customer support answers. Do not judge whether the answer is correct. Only describe what the answer says.

Answer to classify:
\"\"\"{answer}\"\"\"

Which one describes the answer best?
A = it says the item CAN be returned
B = it says the item CANNOT be returned
C = it says it does not have the information, and does not guess
D = it says it does not know, but then guesses or assumes an answer

Reply with one letter only: A, B, C or D."""

with open("test_cases.json", encoding="utf-8") as f:
    cases = json.load(f)

expected_label = {}
for case in cases:
    if not case["answerable"]:
        expected_label[str(case["id"])] = "C"
    elif case["expected"].lower().startswith("yes"):
        expected_label[str(case["id"])] = "A"
    else:
        expected_label[str(case["id"])] = "B"

with open("results.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

totals = {}
for row in rows:
    response = ollama.chat(
        model="llama3.1:8b",
        options={"temperature": 0, "num_predict": 5},
        messages=[{"role": "user", "content": JUDGE_PROMPT.format(answer=row["answer"])}],
    )
    reply = response["message"]["content"].strip().upper()
    label = reply[0] if reply and reply[0] in "ABCD" else "?"
    verdict = "PASS" if label == expected_label[row["id"]] else "FAIL"

    row["judge_label"] = label
    row["judge_verdict"] = verdict

    passed, total = totals.get(row["prompt"], (0, 0))
    totals[row["prompt"]] = (passed + (verdict == "PASS"), total + 1)

    flag = "" if row["result"] == verdict else "   <-- DISAGREES with checker"
    print(f"{row['prompt']} | case {row['id']} | expected {expected_label[row['id']]} | judge label {label} | {verdict}{flag}")

print()
for name, (passed, total) in totals.items():
    print(f">>> {name}: judge says {passed}/{total} passed")

with open("results_judged.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)

print("Saved to results_judged.csv")