"""Ciclo de aprendizado: o palete aprovado vira exemplo e a rede é retreinada.

O coração do programa (usuário, 2026-12-04): o programa propõe → a pessoa aprova ou ajusta
("precisa mais reforço" / "reforçado demais") → o programa propõe de novo → ao aprovar
(GERAR DESENHO) o palete vira exemplo e a rede aprende, para cada vez precisar corrigir menos.

- `registrar`: guarda o palete aprovado em `aprovados.csv` (mesmas colunas da base de
  exemplos + quando, quem e os ajustes feitos). O mesmo desenho gerado de novo substitui a
  linha antiga (a última aprovação é a que vale).
- `retreinar`: junta a base dos desenhos (`exemplos.csv`) com os aprovados e treina a rede
  de novo (segundos). O aprovado é a decisão mais nova e conferida por uma pessoa, então tem
  de pesar mais que 1 exemplo no meio de 400. Mas NÃO repetindo o mesmo ponto (a rede só
  decoraria aquela medida: overfitting; pedido do usuário, 2026-12-15): ele entra uma vez
  + `VIZINHOS` variações com medidas parecidas, só as que as regras escritas tratam do
  mesmo jeito (mesmo nº de madeiras pelas regras). Assim a rede aprende a REGIÃO ("nesta
  faixa de medidas o palete é assim") e continua livre para mudar quando a medida muda de
  verdade (outra faixa de regra).

Tudo fica em dados/ (fora do Git): são medidas reais da empresa (ADR 0002).
"""

from __future__ import annotations

import csv
import random
from dataclasses import replace
from datetime import datetime
from pathlib import Path

from desenho_paletes.base.exemplos import COLUNAS
from desenho_paletes.base.gerador import (
    LARGURA_MADEIRA,
    qtd_madeiras_baixo,
    qtd_madeiras_cima,
)
from desenho_paletes.rede.modelo import Amostra
from desenho_paletes.servicos.proposta import PropostaCompleta

ARQUIVO = "aprovados.csv"
MODELO = "modelo_palete.joblib"
BASE = "exemplos.csv"
VIZINHOS = 8  # variações de cada aprovado (ver `vizinhos`)
TOLERANCIA = 0.06  # quanto as medidas podem variar (±6%) para contar como "parecida"
# "padrao": o padrão de reforço escolhido (o toco que vira peça inteira esconde o padrão)
COLUNAS_APROVADO = [*COLUNAS, "quando", "quem", "ajustes", "padrao"]


def _pecas(lista: list[tuple[int, float]]) -> str:
    return " ".join(f"{q}x{c:g}" for q, c in lista)


def linha_da_proposta(pr: PropostaCompleta, arquivo: str, quem: str = "") -> dict:
    """O palete aprovado no formato da base de exemplos (`base.exemplos.COLUNAS`)."""
    madeiras = [(q, c) for q, c, t in pr.lista if t in ("cima", "baixo")]
    reforcos = [(q, c) for q, c, t in pr.lista if t == "reforco"]
    xs = sorted({round(p.x, 1) for p in pr.pecas if p.tipo == "cima"})
    ys = sorted(p.y for p in pr.pecas if p.tipo == "baixo")
    p = pr.pedido
    return {
        "pasta": "APROVADO", "arquivo": arquivo, "obsoleto": 0,
        "esp": p.esp, "larg": p.larg, "comp": p.comp, "chapa_estimada": 0,
        "pedido_kg": p.pedido_kg,
        "palete_menor": pr.largura, "palete_maior": pr.comprimento,
        "cotas_h": " ".join(f"{round(x + LARGURA_MADEIRA, 1):g}" for x in reversed(xs[1:])),
        "cotas_v": f"{pr.comprimento:g} {round(ys[0], 1):g}" if ys else f"{pr.comprimento:g}",
        "peso_palete_kg": pr.peso_palete_kg,
        "madeiras": _pecas(madeiras), "reforcos": _pecas(reforcos),
        "tem_reforco": int(bool(reforcos)), "qtd_reforcos": sum(q for q, _ in reforcos),
        "conferir": "",
        "quando": datetime.now().strftime("%d/%m/%Y %H:%M"), "quem": quem,
        "ajustes": pr.ajustes.texto(),
        "padrao": pr.padrao_reforco if reforcos else "",
    }


def ler_aprovados(pasta: Path) -> list[dict]:
    caminho = Path(pasta) / ARQUIVO
    if not caminho.exists():
        return []
    with caminho.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f, delimiter=";"))


def registrar(pasta: Path, pr: PropostaCompleta, arquivo: str, quem: str = "") -> dict:
    """Guarda o palete aprovado; o mesmo `arquivo` (desenho e revisão) substitui o antigo."""
    nova = linha_da_proposta(pr, arquivo, quem)
    linhas = [lin for lin in ler_aprovados(pasta) if lin["arquivo"] != arquivo] + [nova]
    caminho = Path(pasta) / ARQUIVO
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with caminho.open("w", newline="", encoding="utf-8-sig") as f:  # -sig: Excel abre acentos
        w = csv.DictWriter(f, COLUNAS_APROVADO, delimiter=";", extrasaction="ignore")
        w.writeheader()
        w.writerows(linhas)
    return nova


def vizinhos(a: Amostra, quantos: int = VIZINHOS, semente: int = 0) -> list[Amostra]:
    """Medidas parecidas com as do aprovado (largura, comprimento, espessura e peso variando
    até ±TOLERANCIA) que as regras tratam como o mesmo palete: mesmo nº de madeiras pelas
    regras e mesmo lado menor × maior. Todas herdam a resposta aprovada (mesmo item, então
    ficam juntas na validação)."""
    sorteio = random.Random(f"{semente}|{a.item}|{a.largura}|{a.comprimento}")
    regra = (qtd_madeiras_cima(a.largura), qtd_madeiras_baixo(a.comprimento))

    def mexer(v):
        return None if v is None else v * (1 + sorteio.uniform(-TOLERANCIA, TOLERANCIA))

    saida = []
    for _ in range(quantos * 5):  # tenta mais vezes: as que mudam a regra são descartadas
        if len(saida) == quantos:
            break
        larg, comp = round(mexer(a.largura)), round(mexer(a.comprimento))
        if larg >= comp or (qtd_madeiras_cima(larg), qtd_madeiras_baixo(comp)) != regra:
            continue
        saida.append(replace(a, largura=larg, comprimento=comp, esp=mexer(a.esp),
                             pedido_kg=mexer(a.pedido_kg)))
    return saida


def retreinar(pasta: Path) -> tuple[int, int]:
    """Treina a rede de novo com os desenhos + os aprovados. Devolve (desenhos, aprovados)."""
    from desenho_paletes.rede.modelo import amostra_da_linha, ler_base, salvar, treinar

    pasta = Path(pasta)
    desenhos = ler_base(pasta / BASE) if (pasta / BASE).exists() else []
    aprovados = [a for a in map(amostra_da_linha, ler_aprovados(pasta)) if a]
    amostras = desenhos + aprovados + [v for a in aprovados for v in vizinhos(a)]
    if len({a.madeiras_cima for a in amostras}) < 2:  # a rede precisa de pelo menos 2 respostas
        raise ValueError("Ainda há poucos exemplos para treinar a rede.")
    salvar(treinar(amostras), pasta / MODELO)
    return len(desenhos), len(aprovados)
