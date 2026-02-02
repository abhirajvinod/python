def validate(ans, key):
    return sum(a == k for a, k in zip(ans, key))
def score(correct):
    return correct * 10
def grade(marks):
    return "A" if marks >= 90 else "B" if marks >= 70 else "C" if marks >= 50 else "Fail"
answers = ['A','B','C','D','A']
key     = ['A','B','C','A','A']
correct = validate(answers, key)
marks = score(correct)
print("Score:", marks)
print("Grade:", grade(marks))