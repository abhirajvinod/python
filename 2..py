def input_marks():
    n = int(input("Enter number of subjects: "))
    marks = []
    for i in range(n):
        marks.append(int(input(f"Marks {i+1}: ")))
    return marks
def total_avg(m):
    total = sum(m)
    avg = total / len(m)
    return total, avg
def grade(avg):
    if avg >= 90: return "A"
    elif avg >= 75: return "B"
    elif avg >= 60: return "C"
    elif avg >= 40: return "D"
    else: return "Fail"
def display(t, a, g):
    print("\nTotal:", t)
    print("Average:", a)
    print("Grade:", g)
m = input_marks()
t, a = total_avg(m)
display(t, a, grade(a))