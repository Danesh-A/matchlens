"""Evaluation framework: runs the agent against questions.json."""
import json
from pathlib import Path

QUESTIONS_PATH = Path(__file__).parent / "questions.json"


def load_questions() -> list[dict]:
    return json.loads(QUESTIONS_PATH.read_text(encoding="utf-8"))


def main() -> None:
    questions = load_questions()
    print(f"Loaded {len(questions)} evaluation questions.")
    # TODO: run each question through the agent and score the answers.


if __name__ == "__main__":
    main()
