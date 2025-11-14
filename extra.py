def getavg(marks):
    return sum(marks) / len(marks)

def getgrade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "D"
def report():
    marks = []
    for i in range(5):
        marks.append(int(input(" enter marks {i+1}:")))
    avg = getavg(marks)
    grade = getgrade(avg)
    
    print('average:', avg)
    print('grade:', grade)
report()