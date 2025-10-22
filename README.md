# Python Mini Projects — Lucão

Pequenos projetos prontos para subir no GitHub e demonstrar:
- domínio de **listas/dicionários**
- **lógica**, **CLI**, **persistência simples** e **requests/BeautifulSoup**

## Projetos

### 1) `cadastro_cli.py`
CRUD de contatos com persistência em JSON.
```bash
python cadastro_cli.py
```

### 2) `password_generator.py`
Gerador de senhas com opções de tamanho e tipos de caracteres.
```bash
python password_generator.py -t 16 --digitos --simbolos
```

### 3) `grade_calculator.py`
Calcula médias de alunos a partir de entradas e exporta para CSV.
```bash
python grade_calculator.py
# depois digite linhas como:
# Ana 8 7.5 9
# Bruno 6 6 7
# (Enter vazio para finalizar)
```

### 4) `simple_web_scraper.py`
Scraper simples usando CSS selector.
```bash
# pegar todos os hrefs da página
python simple_web_scraper.py --url "https://example.com" --selector "a" --attr "href"

# pegar os textos de <h2>
python simple_web_scraper.py --url "https://example.com" --selector "h2"
```

## Requisitos
```bash
pip install -r requirements.txt
```

## Esses projetos tem:
- Código **limpo e comentado**
- **Uso de listas/dicionários**, arquivos JSON e CSV
- CLI com **argparse**
- Web scraping com **requests** e **BeautifulSoup**
