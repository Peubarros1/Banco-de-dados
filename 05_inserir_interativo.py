import sqlite3

conn = sqlite3.connect('projeto.db')
cursor = conn.cursor()

#solictar inputs do usuario
p_cpf = 98712345600
p_nome = 'Jose da Silva'
p_ctt1 = 11987654321
p_ctt2 = 81998887766

cursor.execute("""
INSERT INTO PRODUTOR(CPF_PROD, NOME, CONTATO_1, CONTATO_2)
VALUES (?, ?, ?, ?)
""", (p_cpf, p_nome, p_ctt1, p_ctt2))

conn.commit()

print('Dados adicionados com sucesso')

conn.close()