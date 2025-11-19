# Student Name: Yash Dagar 
# Date: 2025-12-19
# Project: Python Assignment 2


def calculate_average(marks_dict):
    return sum(marks_dict.values()) / len(marks_dict)

def calculate_median(marks_dict):
    values = sorted(marks_dict.values())
    n = len(values)
    return (values[n//2] if n % 2 != 0 else (values[n//2-1] + values[n//2]) / 2)

def find_max_score(marks_dict):
    return max(marks_dict.values())

def find_min_score(marks_dict):
    return min(marks_dict.values())

def assign_grade(score):
    if score >= 90: return "A"
    elif score >= 80: return "B"
    elif score >= 70: return "C"
    elif score >= 60: return "D"
    else: return "F"

def main():
    print("Welcome to GradeBook Analyzer\n1. Manual Input\n2. Read from CSV")
    choice = int(input("Enter choice: "))
    
    marks = {}
    
    if choice == 1:
        n = int(input("Number of students: "))
        for _ in range(n):
            name = input("Enter name: ")
            marks[name] = float(input("Enter marks: "))
    else:
        file = input("Enter CSV filename: ")
        data = pd.read_csv(file)
        marks = dict(zip(data['Name'], data['Marks']))
    
    grades = {name: assign_grade(score) for name, score in marks.items()}
    
    passed = [name for name, score in marks.items() if score >= 40]
    failed = [name for name, score in marks.items() if score < 40]
    
    print("\n--- Grade Analysis ---")
    print(f"Average: {calculate_average(marks):.2f}")
    print(f"Median: {calculate_median(marks):.2f}")
    print(f"Max: {find_max_score(marks)}")
    print(f"Min: {find_min_score(marks)}")
    
    print("\nName\tMarks\tGrade")
    print("---------------------------")
    for name, mark in marks.items():
        print(f"{name}\t{mark}\t{grades[name]}")
    
    print("\nPass:", passed)
    print("Fail:", failed)
    
if __name__ == "__main__":
    main()