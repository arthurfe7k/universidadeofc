from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel
)
from PySide6.QtCore import Qt

from screen.cadastrar import Cadastrar
from screen.listar import Listar

import sys


class App:
    def __init__(self):
        self.app = QApplication(sys.argv)

        self.janela = QWidget()
        self.layout = QVBoxLayout()

        self.janela.setWindowTitle("Sistema Universidade - Dashboard")
        self.janela.resize(500, 350)
        self.janela.setLayout(self.layout)

        self.criar_componentes()
        self.aplicar_estilo()

        self.janela.show()

    def criar_componentes(self):

        titulo = QLabel("Sistema Universitário")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setObjectName("titulo")

        subtitulo = QLabel("Painel Administrativo")
        subtitulo.setAlignment(Qt.AlignCenter)
        subtitulo.setObjectName("subtitulo")

        self.layout.addWidget(titulo)
        self.layout.addWidget(subtitulo)

        self.layout.addStretch()

        botao_listar = QPushButton("Listar Alunos")
        botao_listar.setFixedSize(450, 45)
        botao_listar.clicked.connect(self.abrir_listagem)
        self.layout.addWidget(botao_listar, alignment=Qt.AlignCenter)

        botao_cadastrar = QPushButton("Cadastrar Aluno")
        botao_cadastrar.setFixedSize(450, 45)
        botao_cadastrar.clicked.connect(self.abrir_cadastro)
        self.layout.addWidget(botao_cadastrar, alignment=Qt.AlignCenter)

        self.layout.addStretch()

    def aplicar_estilo(self):
        self.janela.setStyleSheet("""

            QWidget {
                background-color: #0f0f0f;
                color: #bfbfbf;
                font-size: 14px;
            }

            QLabel#titulo {
                font-size: 26px;
                font-weight: bold;
                color: #ff0000;
                margin-bottom: 5px;
            }

            QLabel#subtitulo {
                font-size: 14px;
                color: #9ca3af;
                margin-bottom: 15px;
            }

            QPushButton {
                background-color: #b30000;
                color: #e0e0e0;
                border-radius: 12px;
                font-weight: bold;
                font-size: 14px;
                border: none;
            }

            QPushButton:hover {
                background-color: #e60000;
                color: white;
            }

            QPushButton:pressed {
                background-color: #800000;
                color: white;
            }

            QPushButton:focus {
                outline: none;
            }

        """)

    def abrir_listagem(self):
        self.tela_listagem = Listar(self.app)
        self.tela_listagem.janela.show()

    def abrir_cadastro(self):
        self.tela_cadastro = Cadastrar(self.app)
        self.tela_cadastro.janela.show()


if __name__ == "__main__":
    system = App()
    sys.exit(system.app.exec())