import sqlite3
conn = sqlite3.connect('projeto.db')
cursor = conn.cursor()

#adicionar nova coluna na tabela produtor
cursor.execute("""
ALTER TABLE PRODUTOR
ADD COLUMN CONTATO_3 INTEGER;                              
""")

conn.commit()

print('Coluna adicionada com sucesso')

conn.close()