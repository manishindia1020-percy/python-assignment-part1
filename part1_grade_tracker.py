# ---------------- TASK 1 ----------------

raw_students = [
    {"name": " ayesha SHARMA ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma", "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": " Priya Nair ", "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA", "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ", "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]
# we will clean and convert the data into a better format

students = []

# processing each student one by one
for s in raw_students:
    
    # fixing name formatting
    name = s["name"].strip()
    name = name.title()
    
    # roll number was string, converting
    roll = int(s["roll"])
    
    # marks are in one string → splitting
    parts = s["marks_str"].split(", ")
    
    marks = []
    for p in parts:
        marks.append(int(p))   # converting one by one
    
    # checking name validity
    is_valid = True
    words = name.split()
    
    for w in words:
        if not w.isalpha():
            is_valid = False
    
    if is_valid:
        print(name, "✓ Valid name")
    else:
        print(name, "✗ Invalid name")
    
    # printing profile
    print("="*35)
    print("Student :", name)
    print("Roll No :", roll)
    print("Marks   :", marks)
    print("="*35)
    
    students.append({
        "name": name,
        "roll": roll,
        "marks": marks
    })

# special print for roll 103
for s in students:
    if s["roll"] == 103:
        print(s["name"].upper())
        print(s["name"].lower())

# ---------------- TASK 2 ----------------

# we will work with the first student for this task.
# you can try with others as well, just change the data below.

student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

# grade logic (kept simple)
def get_grade(m):
    if m >= 90:
        return "A+"
    elif m >= 80:
        return "A"
    elif m >= 70:
        return "B"
    elif m >= 60:
        return "C"
    else:
        return "F"

# printing each subject
for i in range(len(subjects)):
    sub = subjects[i]
    m = marks[i]
    print(sub, ":", m, "→", get_grade(m))

# calculations step by step
total = sum(marks)
count = len(marks)
avg = total / count
avg = round(avg, 2)

print("Total marks:", total)
print("Average:", avg)

# highest
max_marks = max(marks)
max_index = marks.index(max_marks)
print("Highest:", subjects[max_index], max_marks)

# lowest
min_marks = min(marks)
min_index = marks.index(min_marks)
print("Lowest:", subjects[min_index], min_marks)


# ---- while loop for new subjects ----

added = 0
# we will keep asking for new subjects and marks until user types "done"

while True:
    sub = input("Enter subject (or done): ")
    
    if sub.lower() == "done":
        break
    
    val = input("Enter marks: ")
    
    try:
        m = float(val)
        
        if m >= 0 and m <= 100:
            subjects.append(sub)
            marks.append(m)
            added += 1
        else:
            print("Marks should be between 0 and 100")
    
    except:
        print("Invalid input, try again")

print("Subjects added:", added)

new_avg = sum(marks) / len(marks)
print("Updated average:", round(new_avg, 2))



# ---------------- TASK 3 ----------------
# we will work with all students for this task, using the cleaned data from Task 1.

class_data = [
 ("Ayesha Sharma", [88,72,95,60,78]),
 ("Rohit Verma", [55,68,49,72,61]),
 ("Priya Nair", [91,85,88,94,79]),
 ("Karan Mehta", [40,55,38,62,50]),
 ("Sneha Pillai", [75,80,70,68,85]),
]

results = []
# we will calculate average and pass/fail status for each student and store in results list
for entry in class_data:
    name = entry[0]
    marks = entry[1]
    
    avg = sum(marks) / len(marks)
    avg = round(avg, 2)
    
    if avg >= 60:
        status = "Pass"
    else:
        status = "Fail"
    
    results.append((name, avg, status))

print("Name | Average | Status")
print("-"*40)
# printing results line by line

for r in results:
    print(r[0], "|", r[1], "|", r[2])

# stats
pass_count = 0
fail_count = 0
# counting pass and fail

for r in results:
    if r[2] == "Pass":
        pass_count += 1
    else:
        fail_count += 1

# printing stats
print("Passed:", pass_count)
print("Failed:", fail_count)

# topper
top = results[0]
for r in results:
    if r[1] > top[1]:
        top = r

print("Topper:", top)
# we can also calculate topper using max function and a key.

# class average
total_avg = 0
for r in results:
    total_avg += r[1]

class_avg = total_avg / len(results)
print("Class Average:", round(class_avg, 2))



# ---------------- TASK 4 ----------------

# we will work with the first student for this task.
# you can try with others as well, just change the data below.

essay = " python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning. "

clean = essay.strip()

print("Title Case:")
print(clean.title())

print("Count of python:", clean.count("python"))

print("Replace:")
print(clean.replace("python", "Python 🐍"))

sent = clean.split(". ")
print("Sentences list:", sent)

# printing line by line
num = 1
for s in sent:
    if not s.endswith("."):
        s = s + "."
    print(num, ".", s)
    num += 1