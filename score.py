import csv
import statistics
scores = []

with open("score.csv", "r", newline="") as file:
    dict_reader = csv.DictReader(file)
    rows = list(dict_reader)

for row in rows:
    scores.append(int(row['Score']))

mean_score = statistics.mean(scores)
median_score = statistics.median(scores)
max_score = max(rows, key=lambda row: int(row['Score']))
min_score = min(rows, key = lambda row: int(row['Score']))

print(f"The mean score is {mean_score}.")
print(f"The median score is {median_score}.")

print(f"The student with the highest score is {max_score['Name']}.")
print(f"The student with the lowest score is {min_score['Name']}.")


