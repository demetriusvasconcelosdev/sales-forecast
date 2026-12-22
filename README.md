# Previsões de vendas com Scikit-Learn

Forecast monthly store revenue with a chronological holdout.

## Run locally

Use Python 3.12 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python analyze.py
python analyze.py path/to/data.csv
```

The default run uses a reproducible demo dataset. Pass a CSV to replace it. Required target column(s) sales. All remaining columns become predictors. Demo features include month.

Results are written to `output/`. Synthetic examples illustrate the technique only. Do not use demo results to make real-world decisions.

## Project structure

Label validation lives in `analysis/domain.py`. The workflow accepts a data source, a training function and a reporting adapter. The CLI connects them and accepts an optional --output directory.

## Verification

Run `python -m unittest discover -s tests` and `python analyze.py` from the repository root.

<!-- fluxo -->
## Análise com dados de demonstração

A divisão preserva a ordem temporal. O modelo aprende com os primeiros 80% dos registros e estima a receita do período final. Compare as previsões com a diagonal de referência.

Execute `python analyze.py` sem argumentos para usar a amostra incluída ou gerada pelo projeto. A execução produz `output/evaluation.png` e grava o resumo em `output/summary.csv`.

**1. Receitas previstas no período reservado para teste**

![Receitas previstas no período reservado para teste](docs/fluxo/1.png)
<!-- /fluxo -->
