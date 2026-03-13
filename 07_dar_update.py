import sqlite3

conn = sqlite3.connect('projeto.db')
cursor = conn.cursor()

#tem que fazer para todas as tabelas

cpf  = 12345678900
novo_nome = 'Ana Silva Silva'
novo_ctt1 = 81992715962
novo_ctt2 = 81998756248

# TABELA PRODUTOR
cursor.execute("""
    UPDATE PRODUTOR
    SET NOME  = ?,
    CONTATO_1  = ?,
    CONTATO_2 = ? 
    WHERE CPF_PROD = ?
    """, (novo_nome, novo_ctt1, novo_ctt2, cpf))

conn.commit()

print('Dados atualizados com sucesso.')

conn.close()