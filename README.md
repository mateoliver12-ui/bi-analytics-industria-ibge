## Revisão da Fase 2 — Feedback do professor

A solução foi revisada para aprimorar a consistência metodológica da análise preditiva, a avaliação das hipóteses de negócio e a aplicação dos indicadores ao contexto do cliente hipotético.

### Analytics — modelo vigente

A regressão linear foi adotada como único modelo de projeção, utilizando 57 observações mensais entre janeiro de 2022 e setembro de 2026.

A avaliação contempla três janelas cronológicas de validação e um holdout de seis meses, correspondente ao período de abril a setembro de 2026, não utilizado na seleção original do modelo.

| Recorte | MAE validação | MAE holdout | Previsão mar/2027 | Intervalo nominal de 95% |
|---|---:|---:|---:|---|
| Indústria geral | 0,663 | 1,849 | 105,74 | 103,22–108,25 |
| Indústria de transformação | 1,157 | 2,097 | 103,19 | 100,08–106,30 |
| Fabricação de alimentos | 1,547 | 3,920 | 108,48 | 102,23–114,72 |

O modelo não superou o benchmark ingênuo de último valor durante o holdout. As previsões devem ser interpretadas como cenários exploratórios de mercado, e não como estimativas diretas da demanda da empresa.

Os resultados anteriores do ARIMA constituem exclusivamente histórico do desenvolvimento do projeto e não representam a previsão vigente.

### Validação da qualidade dos dados

As verificações anteriormente denominadas H1, H2 e H3 foram reclassificadas como:

- V1: reconciliação das taxas e indicadores.
- V2: rastreabilidade e identificação das versões.
- V3: consistência entre SQL e CSV.

Essas verificações representam evidências de qualidade dos dados, e não testes de hipóteses de negócio.

### Hipóteses de negócio

- H1: a indústria de transformação apresentou desaceleração superior à indústria geral entre o segundo e o terceiro trimestre de 2026. Sustentada descritivamente na amostra, com diferença reduzida.
- H2: a fabricação de alimentos apresentou retração inferior à indústria de transformação no mesmo período. Sustentada descritivamente na amostra.
- H3: a regressão linear apresenta desempenho preditivo superior ao benchmark ingênuo no holdout. Não sustentada pelos resultados.

As hipóteses possuem caráter exploratório e não estabelecem relações causais.

### Reprodução da revisão

Executar na raiz do repositório:

```bash
pip install -r revisao_bi/requirements.txt
python revisao_bi/analytics_revisao.py
python revisao_bi/test_revisao.py
python revisao_bi/publicar_revisao.py dashboards/painel.html
```

Os códigos, dados, métricas, gráficos e evidências da revisão estão disponíveis na pasta `revisao_bi/`.

Dashboard executivo:
https://mateoliver12-ui.github.io/bi-analytics-industria-ibge/dashboards/painel.html
