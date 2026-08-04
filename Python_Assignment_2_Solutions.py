# Python Assignment 2: Data Structures - List, Dictionary, Set & Conditional Statements

# -----------------------------
# 1. List (Creation, Modification and Access)
# -----------------------------

# List Creation
age_list = [24, 25, 26, 27, 28]
name_list = ["Sivani", "Ravi", "Priya", "Anil", "Meena"]

print("Age List:", age_list)
print("Name List:", name_list)

# List Operations
name_list.append("Yazhini")
print("After Append:", name_list)

age_list.insert(2, 30)
print("After Insert:", age_list)

name_list.remove("Yazhini")
print("After Remove:", name_list)

age_list.pop()
print("After Pop:", age_list)

age_list.extend([29, 30, 26])
print("After Extend:", age_list)

age_list.sort(reverse=True)
print("Descending Order:", age_list)

print("Maximum Age:", max(age_list))
print("Minimum Age:", min(age_list))
print("Sum of Ages:", sum(age_list))

# Accessing List Elements
print("First Name:", name_list[0])
print("Last Name:", name_list[-1])
print("Index 2 to 4:", name_list[2:5])
print("Reverse Order:", name_list[::-1])

# -----------------------------
# 2. Dictionary
# -----------------------------

student_marks = {
    "Sivani": 90,
    "Ravi": 75,
    "Priya": 88,
    "Anil": 65,
    "Meena": 95
}

print("\nSivani Marks:", student_marks["Sivani"])

student_marks["Janani"] = 80
student_marks["Ravi"] = 82

print("Updated Dictionary:", student_marks)
print("Keys:", student_marks.keys())
print("Values:", student_marks.values())
print("Items:", student_marks.items())

# -----------------------------
# 3. Sets
# -----------------------------

my_set = {'a', 'e', 'i', 'o', 'u', 'a', 'a', 'i'}
print("\nSet:", my_set)
print("Explanation: Duplicate values are removed automatically.")

try:
    my_set[4] = 's'
except TypeError as e:
    print("Error:", e)
    print("Explanation: Sets are unordered and do not support indexing.")

set1 = {1, 3, 5, 7, 9}
set2 = {2, 3, 5, 8, 10}

print("Union:", set1.union(set2))
print("Intersection:", set1.intersection(set2))

# -----------------------------
# 4. Performance Category Program
# -----------------------------

score = int(input("\nEnter your score (0 to 10): "))

if score < 0 or score > 10:
    print("Invalid Score")
elif score > 7:
    print("Above Average: Excellent work! Keep it up.")
elif score >= 4:
    print("Average: Good effort! Keep practicing.")
else:
    print("Below Average: Need to improve your performance. Practice consistently.")
