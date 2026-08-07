import json
import csv

INPUT_PATH_TEXT = "kaggle_dataset/test_dataset/text/questions.jsonl"
OUTPUT_PATH = "submission_dummy.csv"


def predict(entry: dict):
    question = entry["question"]
    if question.startswith("What is the output"):
        return True
    else:
        return 1


def generate_submission(input_path: str, output_path: str):
    with open(input_path) as f, open(output_path, "w", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(["index", "answer"])
        for line in f:
            entry = json.loads(line)
            writer.writerow([entry["index"], predict(entry)])
    print(f"Written to {output_path}")


if __name__ == "__main__":
    generate_submission(INPUT_PATH_TEXT, OUTPUT_PATH)
