#!/usr/bin/env python3
"""
simple_web_scraper.py
Coleta dados simples de uma página com CSS selector (título ou links) e exporta CSV.
Destaques para estágio:
- requests + BeautifulSoup
- Tratamento de exceções e argumentos de CLI
- Escrita em CSV
Uso:
python simple_web_scraper.py --url "https://example.com" --selector "a" --attr "href"
"""
import argparse
import csv
import sys
import requests
from bs4 import BeautifulSoup

def fetch(url: str) -> str:
    try:
        resp = requests.get(url, timeout=15)
        resp.raise_for_status()
        return resp.text
    except requests.RequestException as e:
        print(f"Erro ao buscar URL: {e}", file=sys.stderr)
        sys.exit(1)

def parse(html: str, selector: str, attr: str | None):
    soup = BeautifulSoup(html, "html.parser")
    elems = soup.select(selector)
    data = []
    for el in elems:
        if attr:
            val = el.get(attr)
        else:
            val = el.get_text(strip=True)
        if val:
            data.append(val)
    return data

def main():
    p = argparse.ArgumentParser(description="Scraper simples por CSS selector.")
    p.add_argument("--url", required=True, help="URL para coletar")
    p.add_argument("--selector", required=True, help="CSS selector (ex: 'a', 'h2.title')")
    p.add_argument("--attr", default=None, help="Atributo opcional (ex: href). Se omitido, pega o texto.")
    p.add_argument("--out", default="scraper_output.csv", help="Nome do CSV de saída")
    args = p.parse_args()

    html = fetch(args.url)
    itens = parse(html, args.selector, args.attr if args.attr else None)
    if not itens:
        print("Nenhum item encontrado para esse seletor/atributo.")
        return

    with open(args.out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["valor"])
        for v in itens:
            w.writerow([v])
    print(f"Coleta concluída! {len(itens)} itens salvos em {args.out}")

if __name__ == "__main__":
    main()
