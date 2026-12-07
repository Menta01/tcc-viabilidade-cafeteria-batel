# Análise de Viabilidade: Cafeteria no Batel (Curitiba-PR)

Trabalho de Conclusão de Curso da Pós-Graduação em Análise de Dados e Big Data (PUCPR), orientado pelo Prof. Manoel.

Análise de viabilidade comercial para abertura de uma cafeteria no bairro Batel, em Curitiba, combinando dados de alvarás, perfil do bairro e índices imobiliários.

## Objetivo

Responder se vale a pena abrir uma cafeteria no Batel: quantas cafeterias já concorrem no bairro, onde elas estão e quantas vendas por dia seriam necessárias para cobrir os custos.

## Metodologia

1. **Coleta:** dados obtidos diretamente das fontes oficiais (ver seção Fontes).
2. **ETL:** limpeza e transformação com Pandas.
3. **Análise:** concentração de estabelecimentos gastronômicos (CNAE 5611-2/03) no Batel e custo de locação por m².
4. **Visualização:** mapa interativo com Folium.

## Estrutura

```
├── notebooks/
│   └── tcc_batel.ipynb    # análise completa
├── scripts/
│   └── download_dados.py  # baixa as bases das fontes originais
├── resultados/            # tabelas e gráficos gerados
├── requirements.txt
└── README.md
```

## Como reproduzir

```bash
git clone https://github.com/Menta01/tcc-viabilidade-cafeteria-batel.git
cd tcc-viabilidade-cafeteria-batel
pip install -r requirements.txt
python scripts/download_dados.py
```

Depois, abra `notebooks/tcc_batel.ipynb` (também roda no Google Colab).

## Fontes e licenças

Os dados brutos não são redistribuídos neste repositório. Eles são baixados diretamente das fontes:

- **Base de Alvarás:** Prefeitura de Curitiba, [Portal de Dados Abertos](https://www.curitiba.pr.gov.br/servicos/portal-de-dados-abertos/adote-uma-arvore/643). Licença: [verificar e preencher].
- **Perfil do bairro:** IPPUC, [link]. Termos: [verificar e preencher].
- **Índice FipeZAP Comercial:** [Fipe](https://www.fipe.org.br). Termos: [verificar e preencher]. Os valores usados são citados nas análises.

## Resultados

Foram identificadas **21 cafeterias concorrentes** no Batel (CNAE 5611-2/03 como atividade principal, validadas dentro do polígono oficial do bairro). O ponto de equilíbrio é de **~21 vendas por dia** (637/mês, R$ 33.105,72/mês), com custos fixos de R$ 18.208,14/mês — aluguel de 60 m² a R$ 70,20/m², média de salas comerciais no Batel.

## Autor

Nicolas Menta Livrari · [LinkedIn](https://linkedin.com/in/nicolasmenta)
