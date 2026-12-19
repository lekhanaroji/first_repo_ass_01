
# Q2: Student Marks Analysis

# Get student name
name = input("Enter student name: ")

# Get marks
marks = []

for i in range(1, 4):
    mark = int(input(f"Enter subject {i} marks: "))
    marks.append(mark)

# Calculate total and average
total = sum(marks)
average = total / len(marks)

# Find highest and lowest marks
highest = max(marks)
lowest = min(marks)

# Display results
print("\nStudent Marks Report")
print("Name:", name)
print("Marks:", marks)
print("Total:", total)
print("Average:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
