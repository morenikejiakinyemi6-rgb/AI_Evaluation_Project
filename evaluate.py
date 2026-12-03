
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

# 1. Load environment variables
load_dotenv()

# 2. Configure the API
client = OpenAI(max_retries=0)
MODEL = "gpt-6-luna"

# 3. Load benchmark dataset
questions = pd.read_csv("questions.csv", dtype=str)

# 4. Create an empty list for results
results = []

# 5. Define answer normalization
def normalize(answer):
    return str(answer).strip().casefold()

# 6. Evaluate each question
for index, row in questions.iterrows():

    task_id = row["task_id"]
    question = row["question"]
    reference = row["reference_answer"]

    print(f"Evaluating question {task_id}...")

    response = client.responses.create(
        model=MODEL,
        input=f"{question}\nProvide only the exact answer.",
        max_output_tokens=256,
        store=False
    )

    model_answer = response.output_text

    # 7. Grade the response
    grade = int(
        normalize(model_answer) == normalize(reference)
    )

    # 8. Record token usage
    input_tokens = response.usage.input_tokens
    output_tokens = response.usage.output_tokens

    # 9. Estimate API cost
    cost = (
        input_tokens * 0.10 +
        output_tokens * 0.50
    ) / 1_000_000

    # 10. Store the result
    results.append({
        "task_id": task_id,
        "model": MODEL,
        "question": question,
        "reference_answer": reference,
        "model_answer": model_answer,
        "grade": grade,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "estimated_cost_usd": cost
    })

    print(f"Answer: {model_answer}")
    print(f"Grade: {grade}")
    print("-" * 40)

    # Save progress after each completed question
    pd.DataFrame(results).to_csv(
        "results.csv", index=False
    )

# 11. Convert results into a DataFrame
results_df = pd.DataFrame(results)

# 12. Calculate evaluation metrics
total = len(results_df)
correct = results_df["grade"].sum()
incorrect = total - correct
accuracy = (correct / total) * 100
total_cost = results_df["estimated_cost_usd"].sum()

# 13. Display evaluation summary
print("\n===== EVALUATION SUMMARY =====")
print(f"Model: {MODEL}")
print(f"Total questions: {total}")
print(f"Correct: {correct}")
print(f"Incorrect: {incorrect}")
print(f"Accuracy: {accuracy:.2f}%")
print(f"Estimated cost: ${total_cost:.6f}")
print("Results saved to results.csv")
