# LLM Prompt Evaluation Harness

A small Python tool that tests how well different system prompts make a local LLM
(llama3.2:3b via Ollama) answer customer-support questions using only a given context
(a fictional return policy).

## What it does
- Runs 14 test cases (answerable questions, trap questions with no answer in the
  context, and one Greek-language question) against two prompt versions.
- Scores answers with (1) a keyword checker and (2) an LLM-as-judge.
- Saves every answer to CSV for manual review.

## Files
- `test_cases.json` - the test cases and expected answers
- `run_compare.py` - runs both prompts and applies the keyword checker
- `run_judge.py` - classifies saved answers with an LLM judge (model chosen on the command line)

## Prompts compared
- **v1_weak:** "You are a helpful assistant."
- **v2_strict:** "Answer only from the provided context. If it does not contain the
  answer, say you don't have that information."

## Findings
1. **The strict prompt was better, but by less than the first score suggested.**
   The first run showed 4/8 vs 8/8. After reading the failures, most of v1's
   failures were checker mistakes (answers starting with "Unfortunately" or
   "not aware" were marked wrong). Corrected, v1 failed mainly on the trap questions,
   where it guessed ("it's likely...", "typically...") instead of admitting it
   didn't know.
2. **Keyword checkers break easily.** I fixed three separate blind spots and still
   had a false pass: the Greek answer passed only because it contained no English
   negative words.
3. **A judge model can be wrong too.** My first rubric-based judge failed almost
   every answer, including obviously correct ones. Simplifying the task (classify
   what the answer says, then let Python compare it with the expected label) fixed it.
4. **A bigger judge was not automatically better.** llama3.1:8b fixed one mistake
   made by llama3.2:3b and made others. Both misread answers that admit missing
   information and then add related facts.
5. **Subtle hallucinations slip through.** One answer correctly said the policy
   did not mention a restocking fee, but added "original packaging and tags", and
   "tags" is not in the context. Neither automated method caught it.
6. **Language quality is a separate problem.** The 3B model's Greek answers mixed
   in English, Portuguese and even Thai words. The checker and the judge only
   looked at meaning, so only a human reader caught it.

## Limitations and future work
- Only 14 test cases and one fictional policy.
- The same family of small models writes and judges answers.
- Run each test several times to measure variation between runs.
- Add a separate language-quality check.
- Flag details in answers that do not appear in the context.

## How to run
1. Install Ollama and run `ollama pull llama3.2:3b`.
2. `python -m venv venv`, activate it, then `pip install ollama`.
3. `python run_compare.py`, then `python run_judge.py llama3.2:3b`.
