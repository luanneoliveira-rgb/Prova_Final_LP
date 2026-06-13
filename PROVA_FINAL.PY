def ler_nota(avaliacao):
    while True:
        nota = float(input(f"Digite a nota {avaliacao}: "))

        if 0 <= nota <= 10:
            return nota

        print("Nota inválida! Digite um valor entre 0 e 10.")


disciplinas = {
    1: ("PLA001", "Programming Logic and Algorithms"),
    2: ("APPM01", "Applied Mathematics"),
    3: ("SQL001", "SQL Fundamentals"),
    4: ("SE001", "Software Engineering"),
    5: ("CT001", "Collaboration Tools"),
    6: ("CYB001", "Cybersecurity"),
    7: ("NOSQL01", "noSQL Databases")
}

nome_aluno = input("Nome do aluno: ")

resultados = []

continuar = "S"

while continuar == "S":

    print("\n===== DISCIPLINAS DISPONÍVEIS =====")

    for numero, dados in disciplinas.items():
        codigo, nome_disc = dados
        print(f"{numero} - {codigo} - {nome_disc}")

    opcao = int(input("\nEscolha a disciplina: "))

    while opcao not in disciplinas:
        opcao = int(input("Opção inválida. Escolha novamente: "))

    codigo, disciplina = disciplinas[opcao]

    print(f"\nDisciplina selecionada: {disciplina}")

    p1 = ler_nota("P1")
    p2 = ler_nota("P2")
    pd = ler_nota("PD")
    pp1 = ler_nota("Pp1")
    pp2 = ler_nota("Pp2")
    pp3 = ler_nota("Pp3")

    media = (p1 + p2 + pd + pp1 + pp2 + pp3) / 6

    if media >= 6:
        situacao = "APROVADO"
    elif media >= 4:
        situacao = "RECUPERAÇÃO"
    else:
        situacao = "REPROVADO"

    resultados.append((disciplina, codigo, media, situacao))

    continuar = input(
        "\nDeseja calcular outra disciplina? (S/N): "
    ).upper()


print("\n===================================")
print("RELATÓRIO FINAL DO ALUNO")
print("Aluno:", nome_aluno)
print("===================================")

for disciplina, codigo, media, situacao in resultados:
    print(f"\nDisciplina: {disciplina}")
    print(f"Código: {codigo}")
    print(f"Média: {media:.2f}")
    print(f"Situação: {situacao}")

print("\nFim do programa.")

input("\nPressione ENTER para fechar o programa...")