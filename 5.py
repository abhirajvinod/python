attendance = {}
def mark_attendance(name, status):
    attendance[name] = status
def working_days():
    return sum(1 for s in attendance.values() if s == "Present")
def report():
    print("Attendance Report")
    for n, s in attendance.items():
        print(n, ":", s)
    print("Total Working Days:", working_days())
mark_attendance("Rahul", "Present")
mark_attendance("Anita", "Absent")
mark_attendance("Kiran", "Present")
report()