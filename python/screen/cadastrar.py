from modules.mysql import MySQL
from modules.aluno import Aluno

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox
)


class Cadastrar:
    def __init__(self, app):
        self.app = app
        self.janela = QWidget()
        self.layout = QVBoxLayout()
        self.banco = MySQL()

        self.campos = {}

        self.configurar_janela()
        self.criar_componentes()
        self.aplicar_estilo()

    def configurar_janela(self):
        self.janela.setWindowTitle("Cadastrar Aluno")

        screen = self.app.primaryScreen().geometry()
        largura = int(screen.width() * 0.4)
        altura = int(screen.height() * 0.6)

        self.janela.resize(largura, altura)
        self.janela.setMinimumSize(400, 500)
        self.janela.setLayout(self.layout)

    def criar_componentes(self):

        componentes = {
            "nome": "Digite seu nome:",
            "email": "Digite seu email:",
            "cpf": "Digite seu cpf:",
            "telefone": "Digite seu telefone:",
            "endereco": "Digite seu endereco:"
        }

        for chave, valor in componentes.items():

            label = QLabel(valor)
            campo = QLineEdit()

            self.layout.addWidget(label)
            self.layout.addWidget(campo)

            self.campos[chave] = campo

        botao_cadastro = QPushButton("Cadastrar")
        self.layout.addWidget(botao_cadastro)

        botao_cadastro.clicked.connect(self.cadastrar)

    # cores
    def aplicar_estilo(self):
        self.janela.setStyleSheet("""

            QWidget {
                background-color: #0f0f0f;
                color: #bfbfbf;
                font-size: 14px;
            }

            QLabel {
                margin-top: 8px;
                font-weight: 500;
                color: #d0d0d0;
            }

            QLineEdit {
                background-color: #1a1a1a;
                border: 1px solid #333333;
                border-radius: 6px;
                padding: 8px;
                color: #e0e0e0;
            }

            QLineEdit:focus {
                border: 2px solid #b30000;
                background-color: #1f1f1f;
            }

            QPushButton {
                background-color: #b30000;
                color: #e0e0e0;
                border-radius: 10px;
                padding: 10px;
                font-weight: bold;
                margin-top: 15px;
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

    def validar_campos(self):

        dados = {chave: campo.text().strip() for chave, campo in self.campos.items()}

        for chave, valor in dados.items():
            if not valor:
                return False, f"O campo '{chave}' não pode estar vazio."

        if not dados["cpf"].isdigit() or len(dados["cpf"]) != 11:
            return False, "CPF deve conter exatamente 11 números."

        return True, dados

    def cadastrar(self):

        valido, resultado = self.validar_campos()

        if not valido:
            QMessageBox.warning(
                self.janela,
                "Validação",
                resultado
            )
            return

        aluno = Aluno(
            resultado["nome"],
            resultado["email"],
            resultado["cpf"],
            resultado["telefone"],
            resultado["endereco"],
        )

        try:
            self.banco.connect()
            aluno.cadastrar(self.banco)

            QMessageBox.information(
                self.janela,
                "Sucesso",
                "Aluno Cadastrado!"
            )

            self.limpar_campos()

        except Exception as e:
            QMessageBox.critical(
                self.janela,
                "Erro",
                f"Erro ao Cadastrar: {e}"
            )

        finally:
            self.banco.disconnect()

    def limpar_campos(self):
        for campo in self.campos.values():
            campo.clear()