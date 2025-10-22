#!/usr/bin/env python3
"""
cadastro_cli_v2.py
CRUD de contatos com:
- Validações (nome obrigatório, e-mail opcional com verificação simples)
- Normalização básica de telefone (mantém dígitos e símbolos comuns)
- Listagem ordenada por nome (case-insensitive)
- Busca por nome (filtro contém, sem diferenciar maiúsc/minúsc)
- Robustez na leitura do JSON (recupera de arquivo corrompido)
- Confirmação antes de remover
- Evita duplicidade exata de nome (opcional, configurável)
Destaques para estágio:
- Estrutura de dados com listas e dicionários
- Persistência simples em arquivo
- CLI clara com menu
"""
from __future__ import annotations

import json
import os
import re
from typing import List, Dict, Any, Optional

ARQ = "contatos.json"
EVITAR_DUPLICIDADE_NOME = True  # define se impede adicionar contato com o mesmo nome exato


def _json_load_safe(caminho: str) -> List[Dict[str, Any]]:
    """Lê JSON de forma resiliente. Se arquivo não existir, retorna lista vazia.
    Se corrompido, cria backup e retorna lista vazia."""
    if not os.path.exists(caminho):
        return []
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list):
            return data
        # Se o JSON existe mas não é uma lista, tratar como corrompido
        raise ValueError("Formato inesperado (não é lista)")
    except Exception as e:
        # cria backup e reinicia
        backup = f"{caminho}.bak"
        try:
            os.replace(caminho, backup)
            print(f"Aviso: arquivo JSON estava corrompido. Backup criado em '{backup}'. Iniciando novo cadastro.")
        except Exception:
            print("Aviso: problema ao criar backup do JSON corrompido. Iniciando novo cadastro.")
        return []


def carregar_contatos() -> List[Dict[str, Any]]:
    return _json_load_safe(ARQ)


def salvar_contatos(contatos: List[Dict[str, Any]]) -> None:
    with open(ARQ, "w", encoding="utf-8") as f:
        json.dump(contatos, f, ensure_ascii=False, indent=2)


def validar_email(email: str) -> bool:
    """Validação simples de e-mail. Aceita vazio como válido (opcional)."""
    if not email:
        return True
    # Regex simples e prática (não cobre 100% dos casos, mas é suficiente para CLI)
    padrao = r'^[^@\s]+@[^@\s]+\.[^@\s]+$'
    return re.match(padrao, email) is not None


def normalizar_telefone(tel: str) -> str:
    """Mantém dígitos e símbolos comuns de telefone. Remove espaços duplicados."""
    tel = tel.strip()
    # Permite + (código do país), (), -, espaço
    # Remove caracteres estranhos
    permitido = set("+()- 0123456789")
    tel = "".join(ch for ch in tel if ch in permitido)
    # Normaliza múltiplos espaços
    tel = re.sub(r"\s+", " ", tel).strip()
    return tel


def ordenar_por_nome(contatos: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return sorted(contatos, key=lambda c: (c.get("nome") or "").casefold())


def listar(contatos: List[Dict[str, Any]]) -> None:
    contatos_ordenados = ordenar_por_nome(contatos)
    if not contatos_ordenados:
        print("Nenhum contato cadastrado.")
        return
    print("\n== Contatos (ordenados por nome) ==")
    for i, c in enumerate(contatos_ordenados, start=1):
        nome = c.get("nome", "")
        email = c.get("email", "-") or "-"
        telefone = c.get("telefone", "-") or "-"
        print(f"{i}. {nome} | {email} | {telefone}")


def _input_nao_vazio(prompt: str) -> str:
    while True:
        valor = input(prompt).strip()
        if valor:
            return valor
        print("Valor obrigatório. Tente novamente.")


def _coletar_dados_edicao(padrao: Dict[str, Any]) -> Dict[str, Any]:
    print("Pressione ENTER para manter o valor atual.")
    nome = input(f"Novo nome [{padrao.get('nome','')}]: ").strip() or padrao.get('nome', '')
    while not nome:
        print("Nome é obrigatório.")
        nome = input(f"Novo nome [{padrao.get('nome','')}]: ").strip() or padrao.get('nome', '')
    email = input(f"Novo email [{padrao.get('email','')}]: ").strip()
    while not validar_email(email):
        print("E-mail inválido. Ex: pessoa@dominio.com")
        email = input(f"Novo email [{padrao.get('email','')}]: ").strip()
    telefone = input(f"Novo telefone [{padrao.get('telefone','')}]: ").strip()
    telefone = normalizar_telefone(telefone) if telefone else padrao.get('telefone','')
    return {"nome": nome, "email": email, "telefone": telefone}


def adicionar(contatos: List[Dict[str, Any]]) -> None:
    nome = _input_nao_vazio("Nome: ")
    email = input("Email (opcional): ").strip()
    while not validar_email(email):
        print("E-mail inválido. Ex: pessoa@dominio.com")
        email = input("Email (opcional): ").strip()
    telefone = input("Telefone (opcional): ").strip()
    telefone = normalizar_telefone(telefone) if telefone else ""

    if EVITAR_DUPLICIDADE_NOME:
        nomes_existentes = {c.get("nome","").casefold() for c in contatos}
        if nome.casefold() in nomes_existentes:
            print("Já existe um contato com esse nome. Operação cancelada.")
            return

    contatos.append({"nome": nome, "email": email, "telefone": telefone})
    salvar_contatos(contatos)
    print("Contato adicionado!")


def _selecionar_por_indice(contatos: List[Dict[str, Any]], acao: str) -> Optional[int]:
    if not contatos:
        print("Não há contatos.")
        return None
    listar(contatos)
    try:
        idx = int(input(f"Número do contato para {acao}: ")) - 1
        if idx < 0 or idx >= len(contatos):
            raise IndexError
        return idx
    except (ValueError, IndexError):
        print("Índice inválido.")
        return None


def atualizar(contatos: List[Dict[str, Any]]) -> None:
    idx = _selecionar_por_indice(contatos, "atualizar")
    if idx is None:
        return
    contato = contatos[idx]
    print(f"Atualizando: {contato.get('nome','(sem nome)')}")
    novos = _coletar_dados_edicao(contato)

    if EVITAR_DUPLICIDADE_NOME:
        # Garante que o novo nome não colide com outro contato
        for i, c in enumerate(contatos):
            if i != idx and (c.get("nome","").casefold() == novos["nome"].casefold()):
                print("Já existe outro contato com esse nome. Operação cancelada.")
                return

    contato.update(novos)
    salvar_contatos(contatos)
    print("Contato atualizado!")


def remover(contatos: List[Dict[str, Any]]) -> None:
    idx = _selecionar_por_indice(contatos, "remover")
    if idx is None:
        return
    contato = contatos[idx]
    conf = input(f"Tem certeza que deseja remover '{contato.get('nome','')}'? (s/N): ").strip().lower()
    if conf == "s":
        contatos.pop(idx)
        salvar_contatos(contatos)
        print("Contato removido.")
    else:
        print("Operação cancelada.")


def buscar(contatos: List[Dict[str, Any]]) -> None:
    termo = input("Buscar por nome (parte do nome, case-insensitive): ").strip()
    if not termo:
        print("Termo de busca vazio.")
        return
    termo_cf = termo.casefold()
    filtrados = [c for c in contatos if termo_cf in (c.get("nome","").casefold())]
    if not filtrados:
        print("Nenhum contato encontrado.")
        return
    print("\n== Resultados ==")
    for i, c in enumerate(ordenar_por_nome(filtrados), start=1):
        print(f"{i}. {c.get('nome','')} | {c.get('email','-') or '-'} | {c.get('telefone','-') or '-'}")


def menu() -> None:
    contatos = carregar_contatos()
    opcoes = {
        "1": lambda: listar(contatos),
        "2": lambda: adicionar(contatos),
        "3": lambda: atualizar(contatos),
        "4": lambda: remover(contatos),
        "5": lambda: buscar(contatos),
        "6": lambda: print("Saindo...")
    }
    while True:
        print("\n=== CADASTRO CLI (v2) ===")
        print("1) Listar (ordenado)")
        print("2) Adicionar")
        print("3) Atualizar")
        print("4) Remover")
        print("5) Buscar por nome")
        print("6) Sair")
        escolha = input("Escolha: ").strip()
        if escolha == "6":
            break
        acao = opcoes.get(escolha)
        if acao:
            acao()
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()
