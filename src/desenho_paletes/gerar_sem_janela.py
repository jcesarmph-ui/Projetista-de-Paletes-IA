"""Gera o desenho do palete (DXF e PDF) SEM abrir janela, para o n8n/Power Automate chamarem.

Uso (um item por chamada):
    python -m desenho_paletes.gerar_sem_janela --esp 1,5 --larg 620 --comp 250 --kg 8591 \
        --saida "C:/pasta/de/saida" --nome MOBL0227

Imprime UMA linha de JSON na saída padrão (o n8n lê o "stdout"):
    {"situacao": "ok", "dxf": "...", "pdf": "...", ...}  ou  {"situacao": "erro", "mensagem": "..."}
Regra de teste: 1 palete, 1 pilha (o plano não traz pilhas/paletes).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from desenho_paletes.base.gerador import Pedido
from desenho_paletes.interface.proposta import numero_br
from desenho_paletes.servicos.proposta import propor


def _nome_seguro(nome: str) -> str:
    return re.sub(r"[^\w.-]+", "_", nome).strip("_") or "palete"


def gerar(esp: float, larg: float, comp: float, kg: float, saida: Path, nome: str) -> dict:
    from desenho_paletes.desenho.gerar_dxf import gerar_dxf
    from desenho_paletes.desenho.gerar_pdf import gerar_pdf

    saida.mkdir(parents=True, exist_ok=True)
    pedido = Pedido(esp=esp, larg=larg, comp=comp, pedido_kg=kg, paletes=1, pilhas=1)
    proposta = propor(pedido)
    base = _nome_seguro(nome)
    dxf = gerar_dxf(proposta, saida / f"{base}.dxf")
    pdf = gerar_pdf(proposta, saida / f"{base}.pdf")
    return {
        "situacao": "ok",
        "nome": nome,
        "dxf": str(dxf),
        "pdf": str(pdf),
        "palete_mm": [proposta.largura, proposta.comprimento],
        "peso_palete_kg": proposta.peso_palete_kg,
        "avisos": proposta.avisos,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Gera DXF/PDF do palete sem janela.")
    ap.add_argument("--esp", required=True, help="espessura da chapa (mm)")
    ap.add_argument("--larg", required=True, help="largura da chapa (mm)")
    ap.add_argument("--comp", required=True, help="comprimento da chapa (mm)")
    ap.add_argument("--kg", required=True, help="peso do pedido (kg)")
    ap.add_argument("--saida", required=True, help="pasta onde gravar o DXF e o PDF")
    ap.add_argument("--nome", default="palete", help="nome base dos arquivos (ex.: MOBL0227)")
    a = ap.parse_args(argv)
    try:
        r = gerar(numero_br(a.esp), numero_br(a.larg), numero_br(a.comp), numero_br(a.kg),
                  Path(a.saida), a.nome)
    except Exception as erro:  # o n8n precisa de uma resposta, nunca de um travamento
        r = {"situacao": "erro", "mensagem": f"{type(erro).__name__}: {erro}"}
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(r, ensure_ascii=False))
    return 0 if r["situacao"] == "ok" else 1


if __name__ == "__main__":
    raise SystemExit(main())
