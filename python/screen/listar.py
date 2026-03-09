from modules.mysql import MySQL
from modules.aluno import Aluno

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QMessageBox
)

from PySide6.QtWidgets import QAbstractItemView  


class Listar:
    def __init__(self, app):
        self.app = app
        self.janela = QWidget()
        self.layout = QVBoxLayout()
        self.banco = MySQL()

        self.configurar_janela()
        self.criar_componentes()
        self.aplicar_estilo()
        self.carregar_dados()

    def configurar_janela(self):
        self.janela.setWindowTitle("Listagem de Alunos")

        screen = self.app.primaryScreen().geometry()
        largura = int(screen.width() * 0.6)
        altura = int(screen.height() * 0.7)

        self.janela.resize(largura, altura)
        self.janela.setLayout(self.layout)

    def criar_componentes(self):

        self.tabela = QTableWidget()
        self.tabela.setColumnCount(6)
        self.tabela.setHorizontalHeaderLabels(
            ["ID", "Nome", "Email", "CPF", "Telefone", "Excluir"]
        )

        self.tabela.setAlternatingRowColors(True)

        self.tabela.setEditTriggers(QAbstractItemView.NoEditTriggers)  
        self.tabela.setSelectionBehavior(QAbstractItemView.SelectRows)  
        self.tabela.setSelectionMode(QAbstractItemView.SingleSelection)  

        header = self.tabela.horizontalHeader()

        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents)

        self.layout.addWidget(self.tabela)

        botao_atualizar = QPushButton("Atualizar")
        self.layout.addWidget(botao_atualizar)

        botao_atualizar.clicked.connect(self.carregar_dados)

    def aplicar_estilo(self):
        self.janela.setStyleSheet("""

            QWidget {
                background-color: #0f0f0f;
                color: #bfbfbf;
                font-size: 14px;
            }

            QTableWidget {
                background-color: #1a1a1a;
                border: 2px solid #b30000;
                border-radius: 8px;
                gridline-color: #333333;
                alternate-background-color: #141414;
                color: #d0d0d0;
                selection-background-color: #8b0000;
                selection-color: #ffffff;
            }

            QTableWidget::item {
                padding: 6px;
            }

            QTableWidget::item:hover {
                background-color: #330000;
            }

            QHeaderView::section {
                background-color: #b30000;
                color: #e0e0e0;
                padding: 6px;
                border: none;
                font-weight: bold;
            }

            QPushButton {
                background-color: #b30000;
                color: #e0e0e0;
                border-radius: 10px;
                padding: 6px;
                font-weight: bold;
                border: none;
            }

            QPushButton:hover {
                background-color: #e60000;
            }

            QPushButton:pressed {
                background-color: #800000;
            }

            QPushButton:focus {
                outline: none;
            }

        """)

    def carregar_dados(self):

        self.banco.connect()
        alunos = Aluno.listar(self.banco)
        self.banco.disconnect()

        self.tabela.setRowCount(len(alunos))

        for linha, aluno in enumerate(alunos):

            self.tabela.setItem(linha, 0, QTableWidgetItem(str(aluno["id"])))
            self.tabela.setItem(linha, 1, QTableWidgetItem(aluno["nome"]))
            self.tabela.setItem(linha, 2, QTableWidgetItem(aluno["email"]))
            self.tabela.setItem(linha, 3, QTableWidgetItem(aluno["cpf"]))
            self.tabela.setItem(linha, 4, QTableWidgetItem(aluno["telefone"]))

            botao_excluir = QPushButton("Excluir")
            botao_excluir.clicked.connect(
                lambda _, id=aluno["id"]: self.excluir_aluno(id)
            )

            self.tabela.setCellWidget(linha, 5, botao_excluir)

        self.tabela.resizeRowsToContents()

    def excluir_aluno(self, id_aluno):

        confirmacao = QMessageBox.question(
            self.janela,
            "Excluir aluno",
            "Deseja realmente excluir este aluno?",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirmacao == QMessageBox.Yes:

            self.banco.connect()

            query = "DELETE FROM alunos WHERE id = %s"
            self.banco.execute_query(query, (id_aluno,))

            self.banco.disconnect()

            self.carregar_dados()