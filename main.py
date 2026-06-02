import pandas as pd

tasks = pd.read_csv("tasks.csv")

priority_scores = {
    "High": 3,
    "Medium": 2,
    "Low": 1
}

tasks["Score"] = tasks["Priority"].map(priority_scores)

tasks = tasks.sort_values(
    by="Score",
    ascending=False
)

print("\nAI Task Prioritization System\n")
print(tasks)

tasks.to_csv(
    "prioritized_tasks.csv",
    index=False
)

print("\nReport Generated.")