# ---------------- TASK 1 ----------------

raw_students = [
    {"name": " ayesha SHARMA ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma", "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": " Priya Nair ", "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA", "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ", "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

students = []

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