#!/usr/bin/env python3
"""
grade_calculator.py
Calcula médias de alunos e exporta relatório para CSV.
Destaques para estágio:
- Leitura/validação de entrada
- Cálculo e formatação
- Exportação para CSV
"""
import csv

def pedir_notas() -> list[tuple[str, list[float]]]:
    alunos = []
    print("Digite alunos e notas (ex: Ana 8 7.5 9). Enter vazio para finalizar.")
    while True:
        linha = input("> ").strip()
        if not linha:
            break
        partes = linha.split()
        nome = partes[0]
        try:
            notas = [float(x.replace(",", ".")) for x in partes[1:]]
        except ValueError:
            print("Notas inválidas, tente novamente.")
            continue
        if not notas:
            print("Informe ao menos uma nota.")
            continue
        alunos.append((nome, notas))
    return alunos

def calcular_medias(alunos: list[tuple[str, list[float]]]) -> list[tuple[str, float]]:
    return [(nome, sum(notas) / len(notas)) for nome, notas in alunos]

def salvar_csv(resultados: list[tuple[str, float]], arquivo: str = "medias.csv") -> None:
    with open(arquivo, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Aluno", "Média"])
        for nome, media in resultados:
            w.writerow([nome, f"{media:.2f}"])
    print(f"Relatório salvo em {arquivo}")

def main():
    alunos = pedir_notas()
    if not alunos:
        print("Nenhum dado informado.")
        return
    resultados = calcular_medias(alunos)
    print("\n=== Médias ===")
    for nome, media in resultados:
        print(f"{nome}: {media:.2f}")
    salvar_csv(resultados)

if __name__ == "__main__":
    main()
