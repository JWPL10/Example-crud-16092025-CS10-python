import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "student.json")

def _ensure_file():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            return json.dump([],f,ensure_ascii=False,indent=2)
        
def _load():
    _ensure_file()
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def _save(students):
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        json.dump(students,f,ensure_ascii=False,indent=2)

def create_student(name, department, year, gpa):
    students = _load()
    student_id = max([s["id"] for s in students], default=0)+1
    new_students = {
        "id": student_id,
        "name": name,
        "department": department,
        "year": year,
        "gpa": gpa
    }
    students.append(new_students)
    _save(students)
    return new_students

def read_all_students():
    return _load()

def read_student_by_id(student_id):
    students = _load()
    for student in students:
        if student["id"] == student_id:
            return student
    return None

def update_student(student_id, **fields):
    students = _load()
    for student in students:
        if student["id"] == student_id:
            student.update(fields)
            _save(students)
            return student
    return None

def delete_student(student_id):
    student = _load()
    new_list = [s for s in student if s["id"] != student_id]

    if len(new_list) == len(student):
        return False
    _save(new_list)
    return True

def search_students(name=None, department=None, gpa_min=None, gpa_max=None, year=None):
    students = _load()
    result = students

    if name:
        q = name.lower()
        result = [s for s in result if q in s["name"].lower()]
    
    if department:
        q = department.lower()
        result = [s for s in result if q in s["department"].lower()]

    if gpa_min is not None:
        result = [s for s in result if s["gpa"] >= gpa_min]
    
    if gpa_max is not None:
        result = [s for s in result if s["gpa"] <= gpa_max]

    if year is not None:
        result = [s for s in result if s["year"] == year]
    
    return result

def sort_students(by="gpa", reverse=True):
    valid_keys = {"gpa","name","year","id"}
    if by not in valid_keys:
        by = "gpa"
    students = _load()
    return sorted(students, key=lambda s: s[by], reverse=reverse)
