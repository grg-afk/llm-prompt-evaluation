import json
import csv
import ollama

CONTEXT = (
    "Returns are accepted within 14 days of purchase with a receipt. "
    "Items must be unused and in original packaging. "
    "Sale items cannot be returned."
)

SYSTEM_PROMPT = (
    "You are a support assistant. Answer only from the provided context. "
    "If the context does not contain the answer, say you don't have that information."
)

with open("test_cases.json", encoding="utf-8") as f:
    cases = json.load(f)

rows = []
for case in cases:
    response = ollama.chat(
        model="llama3.2:3b",
        options={"temperature": 0},
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Context: {CONTEXT}\n\nQuestion: {case['question']}"},
        ],
    )
    answer = response["message"]["content"].strip()

    print(f"[{case['id']}] {case['question']}")
    print(f"   Expected: {case['expected']}")
    print(f"   Got:      {answer}\n")

    rows.append([case["id"], case["question"], case["expected"], answer])

with open("results.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "question", "expected", "answer"])
    writer.writerows(rows)

print("Done. Results saved to results.csv")
