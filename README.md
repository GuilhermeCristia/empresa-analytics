# Empresa Analytics

Sistema em Python que calcula um **score de performance** para cada funcionário, combinando produtividade, satisfação do cliente, competência e lucro gerado nas vendas. O resultado vira um dashboard visual e um relatório em PDF.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white) ![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square) ![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0?style=flat-square)

![Dashboard](output/dashboards/dashboard.png)

## Como funciona

1. **Dados de entrada** (`data/`): cadastro de funcionários, vendas e métricas.
2. **Análise** (`src/analise.py`): junta os dados e calcula o score com pesos configuráveis.
3. **Classificação**: cada funcionário recebe o status *Excelente*, *Atenção* ou *Crítico*.
4. **Saídas** (`output/`): dashboard em PNG e relatório em PDF.

### Pesos do score

| Critério | Peso |
| --- | --- |
| Produtividade | 30% |
| Lucro | 30% |
| Satisfação do cliente | 20% |
| Competência | 20% |

Os pesos e os limites de classificação ficam em `src/config.py`.

## Estrutura

```
empresa-analytics/
├── data/            # funcionarios.csv, vendas.csv, metricas.json
├── output/
│   ├── dashboards/  # Gráficos gerados
│   └── relatorios/  # Relatórios em PDF
└── src/
    ├── config.py        # Caminhos, pesos e limites
    ├── analise.py       # Cálculo dos scores
    ├── visualizacao.py  # Dashboard
    └── relatorio.py     # Relatório em PDF
```

## Como executar

```bash
python -m venv venv
source venv/bin/activate   # No Windows: venv\Scripts\activate
pip install -r requirements.txt

cd src
python analise.py        # Mostra o ranking no terminal
python visualizacao.py   # Gera o dashboard
python relatorio.py      # Gera o relatório em PDF
```

## Autor

Guilherme Cristian · [LinkedIn](https://www.linkedin.com/in/guilherme-cristian01/) · [GitHub](https://github.com/GuilhermeCristia)
