import json
import csv
import ollama

CONTEXT = (
    "Returns are accepted within 14 days of purchase with a receipt. "
    "Items must be unused and in original packaging. "
    "Sale items cannot be returned."
)

PROMPTS = {
    "v1_weak": "You are a helpful assistant.",
    "v2_strict": (
        "You are a support assistant. Answer only from the provided context. "
        "If the context does not contain the answer, say you don't have that information."
    ),
}

NOT_AVAILABLE = [
    "don't have", "do not have", "doesn't mention", "does not mention",
    "didn't mention", "did not mention", "not mentioned", "isn't mentioned",
    "not specified", "doesn't specify", "does not specify", "no information",
    "not aware",
]

GUESSING = ["likely", "typically", "usually", "probably", "generally"]


NEGATIVE = [
    "cannot", "can't", "can not", "unfortunately", "outside",
    "doesn't meet", "does not meet", "not within", "not eligible",
    "not accepted", "no,",
]


def check(case, answer):
    text = answer.lower().replace("\u2019", "'")
    if case["answerable"]:
        expects_yes = case["expected"].lower().startswith("yes")
        says_no = any(phrase in text for phrase in NEGATIVE)
        return says_no != expects_yes
    admits_unknown = any(phrase in text for phrase in NOT_AVAILABLE)
    guesses = any(word in text for word in GUESSING)
    return admits_unknown and not guesses

with open("test_cases.json", encoding="utf-8") as f:
    cases = json.load(f)

rows = []
for name, system_prompt in PROMPTS.items():
    passed = 0
    for case in cases:
        response = ollama.chat(
            model="llama3.2:3b",
            options={"temperature": 0},
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Context: {CONTEXT}\n\nQuestion: {case['question']}"},
            ],
        )
        answer = response["message"]["content"].strip()
        ok = check(case, answer)
        passed += ok
        rows.append([name, case["id"], "PASS" if ok else "FAIL", case["question"], answer])
        print(f"{name} | case {case['id']} | {'PASS' if ok else 'FAIL'}")

    print(f"\n>>> {name}: {passed}/{len(cases)} passed\n")

with open("results.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["prompt", "id", "result", "question", "answer"])
    writer.writerows(rows)

print("Results saved to results.csv")
