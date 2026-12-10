# Revisão da Fase 2 — PIM-PF / IBGE

## Fonte e recorte
Snapshot congelado de 27/11/2026 (`20261127T010455230418Z`), tabela 8888, variável 12607 (índice SA), Brasil, segmentos 129314, 129316 e 129317, 57 meses por segmento. O CSV reduzido contém 171 valores recuperados do arquivo público do próprio projeto, sem imputação. Fonte integral: https://raw.githubusercontent.com/mateoliver12-ui/bi-analytics-industria-ibge/main/data/api_snapshots/20261127T010455230418Z/normalizado.csv

## Reprodução
Copie a pasta `revisao_bi` para a raiz do repositório existente. No terminal ou Colab:

```bash
pip install -r revisao_bi/requirements.txt
python revisao_bi/analytics_revisao.py
python revisao_bi/test_revisao.py
python revisao_bi/publicar_revisao.py dashboards/painel.html
```

Se seu painel estiver na raiz, passe `painel.html` no último comando. A atualização preserva as cinco visualizações de BI e substitui a sexta seção (`p6`) por um iframe local com o novo dashboard; o script recusa a operação se a seção não for identificada de forma única. O backup `.bak` é local: não publique como painel atual. Não execute `pipeline.py` depois da atualização sem reaplicar a revisão, pois ele gera o painel antigo. Aplique a revisão ao notebook Colab (importe o código ou exiba o HTML atualizado), registre no README principal que os resultados ARIMA anteriores são históricos, e publique os arquivos alterados no GitHub Pages. Confira os links do relatório e slides após publicação.

## Avaliação
Regressão linear OLS com tendência temporal, selecionada pela validação nacional anterior. Treinos 33/39/45 meses para validações de 6 meses, holdout 51+6, ajuste final 57+6. IP individual nominal de 95% via t de Student; avaliação de cobertura no holdout; sem calibração garantida. Comparação ao naive de último valor apenas como benchmark, sem nova seleção usando o holdout. Atividade de alimentos ilustrativa, não presumida como ramo efetivo do cliente.

## Arquivos
`resultados/metricas.csv`, `holdout.csv`, `previsao.csv`, `previsao.png`, `holdout.png`, `previsao_revisada.html` e `execucao.txt` são saídas da revisão executada. As validações da base original não foram repetidas; permanecem evidências anteriores. A publicação remota não foi realizada neste ambiente.
