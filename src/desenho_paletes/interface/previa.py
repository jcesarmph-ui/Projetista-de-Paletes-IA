"""Prévia do desenho antes de salvar (pedido do usuário, 2026-12-07).

O GERAR DESENHO mostra a folha como ficou; só o SALVAR NA PASTA grava na pasta da marcenaria
(e a rede aprende). "Voltar e corrigir" fecha sem salvar nada. "ENSINAR SEM SALVAR" faz a
rede aprender como esse palete deve ficar, sem gravar nada na pasta (2026-12-15).
"""

from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
)


def imagem_do_pdf(pdf: Path, largura: int, altura: int | None = None) -> QPixmap:
    """A 1ª página do PDF como imagem, cabendo inteira em largura × altura (em pixels)."""
    import pymupdf

    pagina = pymupdf.open(pdf)[0]
    zoom = largura / pagina.rect.width
    if altura:
        zoom = min(zoom, altura / pagina.rect.height)
    pix = pagina.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False)
    img = QImage(pix.samples, pix.width, pix.height, pix.stride, QImage.Format.Format_RGB888)
    return QPixmap.fromImage(img.copy())  # copy: a memória do pix some depois


ENSINAR = 2  # código de retorno de "ENSINAR SEM SALVAR" (0 = voltar, 1 = salvar)


class JanelaPrevia(QDialog):
    def __init__(self, pdf: Path, destino: Path, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle(f"Prévia do desenho — {destino.name}")
        self._pdf = pdf
        corpo = QVBoxLayout(self)
        topo = QLabel(f"Confira o desenho. Ao salvar, ele vai para:\n{destino}")
        topo.setObjectName("dica")
        topo.setWordWrap(True)
        corpo.addWidget(topo)
        self.folha = QLabel()
        self.folha.setAlignment(Qt.AlignmentFlag.AlignCenter)
        rolar = QScrollArea()
        rolar.setWidgetResizable(True)
        rolar.setWidget(self.folha)
        corpo.addWidget(rolar, 1)
        botoes = QHBoxLayout()
        self.botao_voltar = QPushButton("Voltar e corrigir")
        self.botao_voltar.setCursor(Qt.CursorShape.PointingHandCursor)
        self.botao_voltar.clicked.connect(self.reject)
        self.botao_salvar = QPushButton("SALVAR NA PASTA")
        self.botao_salvar.setObjectName("principal")
        self.botao_salvar.setCursor(Qt.CursorShape.PointingHandCursor)
        self.botao_salvar.clicked.connect(self.accept)
        self.botao_ensinar = QPushButton("ENSINAR SEM SALVAR")
        self.botao_ensinar.setCursor(Qt.CursorShape.PointingHandCursor)
        self.botao_ensinar.setToolTip("A rede aprende que este é o palete certo para estas "
                                      "medidas (e medidas parecidas), mas nada é gravado na "
                                      "pasta da marcenaria")
        self.botao_ensinar.clicked.connect(lambda: self.done(ENSINAR))
        botoes.addWidget(self.botao_voltar)
        botoes.addStretch(1)
        botoes.addWidget(self.botao_ensinar)
        botoes.addWidget(self.botao_salvar)
        corpo.addLayout(botoes)

    def resizeEvent(self, evento) -> None:  # a folha acompanha o tamanho da janela
        super().resizeEvent(evento)
        # a folha A3 inteira na tela, sem precisar rolar
        largura = max(self.width() - 40, 400)
        altura = max(self.height() - 130, 300)
        self.folha.setPixmap(imagem_do_pdf(self._pdf, largura, altura))
