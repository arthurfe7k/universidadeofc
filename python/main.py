from modules.aluno import Aluno
from modules.mysql import MySQL

banco = MySQL("127.0.0.1.3306",
              'root',
              '',
              'universidade'
)

# banco = MySQL ()

banco.connect()

aluno = Aluno(
    "José Maria",
    "jose.maria@gmsil.com",
    "98765432110",
    "0319444455555",
    "Rua Paineiras, Eldorado, 3000"
    
)

query = aluno.cadastrar()

banco.disconnect()