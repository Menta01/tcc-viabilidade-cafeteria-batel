"""Baixa (ou orienta o download de) as bases usadas no TCC.

As bases NÃO são redistribuídas neste repositório. Este script:

1. Cria a pasta ``data/`` (ignorada pelo git).
2. Verifica se os arquivos já estão em ``data/``.
3. Se faltar algum, mostra onde baixá-lo manualmente no portal oficial.

Arquivos esperados em ``data/``:
- ``2026-08-01_Alvaras_-_Base_de_Dados.csv`` — Base de Alvarás da
  Prefeitura de Curitiba (CSV, separador ``;``, codificação ``latin1``).
  Portal de Dados Abertos de Curitiba:
  https://dadosabertos.curitiba.pr.gov.br/conjuntodado/detalhe/?chave=be211e1f-cff5-44cb-9aaa-1be6b9ec3811
- ``DIVISA_DE_BAIRROS.shp`` (+ ``.dbf``, ``.prj``, ``.shx`` etc., todos na
  mesma pasta) — shapefile Divisa de Bairros do IPPUC:
  https://www.ippuc.org.br/geodownloads/geo.htm

Depois de colocar os arquivos em ``data/``, abra
``notebooks/tcc_batel.ipynb`` e ajuste os caminhos marcados com ``# AJUSTAR``
para apontar para ``data/``.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

ARQUIVOS = {
    "2026-08-01_Alvaras_-_Base_de_Dados.csv": (
        "Base de Alvarás — Prefeitura de Curitiba, "
        "Portal de Dados Abertos: "
        "https://dadosabertos.curitiba.pr.gov.br/conjuntodado/detalhe/?chave=be211e1f-cff5-44cb-9aaa-1be6b9ec3811"
    ),
    "DIVISA_DE_BAIRROS.shp": (
        "Divisa de Bairros — IPPUC (shapefile; baixe também .dbf, .prj e .shx)"
    ),
}


def main() -> None:
    DATA_DIR.mkdir(exist_ok=True)
    faltando = []

    for nome, fonte in ARQUIVOS.items():
        caminho = DATA_DIR / nome
        if caminho.exists():
            print(f"OK: {nome}")
        else:
            faltando.append((nome, fonte))

    if not faltando:
        print("\nTodas as bases já estão em data/. Pode abrir o notebook.")
        return

    print("\nFaltam as seguintes bases (não são baixadas automaticamente,")
    print("pois o portal não expõe uma URL direta estável de download):\n")
    for nome, fonte in faltando:
        print(f"- data/{nome}")
        print(f"  Fonte: {fonte}\n")
    print("Baixe os arquivos e salve-os em data/, depois rode o notebook.")


if __name__ == "__main__":
    main()
