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

- **Base de Alvarás:** Prefeitura de Curitiba, [Portal de Dados Abertos — Base de Alvarás](https://dadosabertos.curitiba.pr.gov.br/conjuntodado/detalhe/?chave=be211e1f-cff5-44cb-9aaa-1be6b9ec3811). Dados acessados por meio do Portal de Dados Abertos de Curitiba. O Portal de Dados Abertos de Curitiba e o órgão de onde foram acessados os dados não garantem sua autenticidade, qualidade, integridade e atualidade após terem sido disponibilizados para uso secundário.
- **Perfil do bairro:** IPPUC, [Divisa de Bairros — Geodownloads](https://www.ippuc.org.br/geodownloads/geo.htm). O shapefile foi usado apenas para validar a localização dos estabelecimentos dentro do bairro e não é redistribuído neste repositório.
- **Índice FipeZAP Comercial:** [Fipe](https://www.fipe.org.br). Usado apenas como referência (valor residencial do Batel, jan/2026, R$ 51,10/m²), citado com a fonte. Nenhum dado do FipeZAP é redistribuído neste repositório. O valor comercial usado no cálculo (R$ 70,20/m²) veio de coleta manual de anúncios no ZAP Imóveis e na OLX, não da base do FipeZAP.

## Resultados

![Mapa da concorrência no Batel](resultados/mapa-concorrencia-batel.png)

- **21 cafeterias concorrentes** em atividade no Batel, com CNAE 5611-2/03 como atividade principal (ou como secundária, desde que a atividade principal fosse do ramo de alimentação), após validação geográfica dentro dos limites oficiais do bairro (IPPUC). O número de estabelecimentos plotados no mapa é menor que o total, porque alguns endereços não foram geocodificados até o número exato — nesses casos, o ponto foi posicionado no trecho correspondente da via.
- **Custo de ocupação de R$ 70,20/m²**, média de três salas comerciais de porte comparável (80–120 m²) anunciadas no ZAP Imóveis e na OLX em ago/2026.
- **Ponto de Equilíbrio de 637 vendas/mês, ~21 vendas por dia** (faturamento mínimo de R$ 33.105,72/mês): aluguel de 60 m² a R$ 4.212,00/mês, custos fixos totais de R$ 18.208,14/mês, ticket médio de R$ 52,00, custo variável de R$ 23,40 por venda (45%) e margem de contribuição unitária de R$ 28,60 (55%).
- **Conclusão:** a viabilidade está condicionada à capacidade de atingir ou superar ~21 vendas diárias em um mercado maduro e disputado — o estudo mostra o volume necessário para cobrir os custos, mas não comprova, por si só, a existência de demanda suficiente. A diferenciação e a captura de fluxo nas porções do bairro com maior circulação e menor saturação de concorrentes são decisivas.

## Autor

Nicolas Menta Livrari · [LinkedIn](https://linkedin.com/in/nicolasmenta)
