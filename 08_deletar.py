import sqlite3

conn = sqlite3.connect('projeto.db')
cursor = conn.cursor()

cpf = 98712345600

cursor.execute("""
    DELETE FROM PRODUTOR
    WHERE CPF_PROD = ? 
    """, (cpf,))

conn.commit()

print('Registro Excluido com Sucesso')

conn.close()