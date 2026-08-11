student_scores = {
    "Anisha": 78,
    "Ravi": 55,
    "Maya": 92,
    "Sagar": 61,
    "Nima": 48
}

# Print every student and score
for student, score in student_scores.items():
    print(f"{student}: {score}")
    
# Create a dictionary containing only students who scored at least 60
students_above_60 = {student: score for student, score in student_scores.items() if score >= 60}
print("Students with scores at least 60:", students_above_60)

# Find the student with the highest score
student_with_highest_score = max(student_scores, key=student_scores.get)
print(f"Student with the highest score: {student_with_highest_score} : {student_scores[student_with_highest_score]}")

# Calculate the average score
average_score = sum(student_scores.values()) / len(student_scores)
print(f"Average score: {average_score:.2f}")