#!/usr/bin/env python3
"""
password_generator.py
Gerador de senhas com opções de tamanho e conjuntos de caracteres.
Destaques para estágio:
- Uso de biblioteca padrão (random, string, argparse)
- Boas práticas de CLI (help, argumentos)
"""
import argparse
import random
import string

def gerar_senha(tamanho: int, maiusculas: bool, minusculas: bool, digitos: bool, simbolos: bool) -> str:
    pool = ""
    if maiusculas: pool += string.ascii_uppercase
    if minusculas: pool += string.ascii_lowercase
    if digitos:    pool += string.digits
    if simbolos:   pool += "!@#$%^&*()-_=+[]{};:,.?/"
    if not pool:
        raise ValueError("Selecione ao menos um tipo de caractere.")
    return "".join(random.choice(pool) for _ in range(tamanho))

def main():
    p = argparse.ArgumentParser(description="Gerador de senhas seguras.")
    p.add_argument("-t", "--tamanho", type=int, default=12, help="Tamanho da senha (padrão: 12)")
    p.add_argument("--no-maiusculas", action="store_true", help="Não usar letras maiúsculas")
    p.add_argument("--no-minusculas", action="store_true", help="Não usar letras minúsculas")
    p.add_argument("--digitos", action="store_true", help="Incluir dígitos")
    p.add_argument("--simbolos", action="store_true", help="Incluir símbolos")
    args = p.parse_args()

    senha = gerar_senha(
        tamanho=args.tamanho,
        maiusculas=not args.no_maiusculas,
        minusculas=not args.no_minusculas,
        digitos=args.digitos,
        simbolos=args.simbolos,
    )
    print(senha)

if __name__ == "__main__":
    main()
