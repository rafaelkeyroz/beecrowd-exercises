n1, n2, n3, n4 = input().split()
n1, n2, n3, n4 = float(n1), float(n2), float(n3), float(n4)

media = ((n1 * 2) + (n2 * 3) + (n3 * 4) + (n4 * 1))/10

if media >= 7:
    print(f"Media: {media:.1f}")
    print("Aluno aprovado.")
elif media >= 5.0 and media <= 6.9:
    exam_value = float(input())
    print(f"Media: {media:.1f}")
    print("Aluno em exame.")
    print(f"Nota do exame: {exam_value:.1f}")
    media_exam = (media + exam_value)/2
    if media_exam >= 5.0:
        print("Aluno aprovado.")
    else:
        print("Aluno reprovado.")
    print(f"Media final: {media_exam}")
else:
    print(f"Media: {media:.1f}")
    print("Aluno reprovado.")

