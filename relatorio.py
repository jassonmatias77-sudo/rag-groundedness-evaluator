"""Relatório HTML autocontido a partir da evidência medida.

Gera `relatorio.html` (sem JavaScript, sem dependências) com as métricas de
`data/evidencia.json` — os números são sempre os da última execução real
(`python main.py --build`).

USO
    python relatorio.py
"""
from __future__ import annotations

import html
import json
import pathlib
from datetime import datetime, timezone

RAIZ = pathlib.Path(__file__).resolve().parent
CORES = ("#22d3ee", "#8b5cf6", "#f59e0b")


def barras(pares: list[tuple[str, float]], limite: float) -> str:
    saida = []
    for i, (nome, valor) in enumerate(pares):
        larg = max(2.0, min(100.0, valor / limite * 100))
        cor = CORES[i % len(CORES)]
        saida.append(
            f'<div class="linha"><span class="rot">{html.escape(nome)}</span>'
            f'<span class="trilha"><span class="barra" style="width:{larg:.1f}%;'
            f'background:{cor}"></span></span><span class="val">{valor:g}</span></div>'
        )
    return "\n".join(saida)


def gerar() -> pathlib.Path:
    ev = json.loads((RAIZ / "data" / "evidencia.json").read_text(encoding="utf-8"))
    pares = [("precisão do detector", ev["precisao"]), ("recall do detector", ev["recall"]),
             ("groundedness médio", ev["groundedness_media"])]
    agora = datetime.now(timezone.utc).astimezone()
    documento = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>rag-groundedness-evaluator — relatório de evidência</title>
<style>
:root {{ color-scheme: dark; }}
body {{ margin: 0; background: #0a0e1a; color: #e2e8f0;
  font-family: system-ui, "Segoe UI", sans-serif; }}
main {{ max-width: 900px; margin: 0 auto; padding: 40px 24px 64px; }}
h1 {{ font-size: 1.6rem; margin: 0 0 6px; }}
.sub {{ color: #94a3b8; margin: 0 0 32px; }}
.cartao {{ background: #111827; border: 1px solid #334155; border-radius: 12px;
  padding: 22px 26px; margin-bottom: 22px; }}
.cartao h2 {{ color: #22d3ee; font-size: 1.05rem; margin: 0 0 6px; }}
.fonte {{ color: #94a3b8; font-size: 0.82rem; margin: 0 0 16px; }}
.linha {{ display: grid; grid-template-columns: 210px 1fr 70px; gap: 12px;
  align-items: center; margin-bottom: 10px; font-size: 0.86rem; }}
.rot {{ color: #cbd5e1; }}
.trilha {{ background: #1e293b; border-radius: 6px; height: 12px; overflow: hidden; }}
.barra {{ display: block; height: 100%; border-radius: 6px; }}
.val {{ text-align: right; color: #e2e8f0; font-variant-numeric: tabular-nums; }}
footer {{ color: #64748b; font-size: 0.78rem; border-top: 1px solid #334155;
  margin-top: 36px; padding-top: 16px; }}
code {{ color: #8b5cf6; }}
</style>
</head>
<body>
<main>
<h1>rag-groundedness-evaluator — relatório de evidência</h1>
<p class="sub">Avaliador de groundedness de RAG (stdlib). Os números abaixo são os
da última execução real; nada é estimado.</p>
<section class="cartao"><h2>Groundedness e detecção de alucinação</h2>
<p class="fonte">{ev['itens']} itens avaliados · {ev['detectadas']} alucinações
detectadas contra o conjunto rotulado</p>
{barras(pares, 1.0)}</section>
<footer>Gerado em {agora:%d/%m/%Y %H:%M} por <code>python relatorio.py</code> a partir
de <code>data/evidencia.json</code> — reproduzível com
<code>python main.py --build</code> + <code>python relatorio.py</code>.</footer>
</main>
</body>
</html>
"""
    destino = RAIZ / "relatorio.html"
    destino.write_text(documento, encoding="utf-8")
    return destino


if __name__ == "__main__":
    print("RELATORIO OK", gerar())