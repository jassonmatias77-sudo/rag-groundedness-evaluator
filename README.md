# Avaliador de RAG: medir alucinação (groundedness)

Avaliador automático de **groundedness** para sistemas RAG: divide cada resposta em
afirmações, verifica cada uma contra o contexto recuperado e mede a taxa de
alucinação com **precisão e recall** — sem depender de outro LLM para julgar.

Distingue o que importa: um RAG pode soar fluido e ainda assim inventar; o
avaliador conta as afirmações ancoradas e as não ancoradas, e reporta o que o
conjunto rotulado realmente suporta.

## O que os números mostram (execução real medida)

| Métrica | Valor |
| --- | --- |
| Itens avaliados | 5 |
| Groundedness médio | 0.6 |
| Alucinações detectadas | 2 |
| Precisão do detector | 1.0 |
| Recall do detector | 1.0 |

Gerados por `python main.py --build` a partir do conjunto rotulado em
`data/`; o gerador recusa publicar um número que não esteja no relatório.

## Como rodar

```
python main.py --build        # gera data/evidencia.json (medido)
python -m unittest -v         # suíte de regras (stdlib)
python relatorio.py           # gera relatorio.html autocontido
```

Python puro (stdlib), sem rede e sem segredos: reproduzível em CI.

## Limitações conhecidas

O conjunto rotulado é pequeno e curado (5 itens): as métricas são uma base de
avaliação, não um benchmark público. O detector usa correspondência textual
normalizada; paráfrases livres exigem um conjunto maior ou um juiz externo.