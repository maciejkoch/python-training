grades = (
    (5, 4, 3),
    (2, 3, 4, 5),
    (5, 5),
    (1, 2, 3, 4, 5)
)


for grade in grades:
    print(f"Avarage grade: {sum(grade) / len(grade)}")