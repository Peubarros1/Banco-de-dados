import sqlite3

# Conexão com o banco
conn = sqlite3.connect('projeto.db')
cursor = conn.cursor()

# Consulta
query = """
  SELECT 
  R1.NOME_BANDA,
    COUNT(R2.CPF) AS qtd_funcionarios
FROM REPRESENTANTE R1
LEFT JOIN REPRESENTANTE R2 ON R1.CPF = R2.CPF_CHEFE
WHERE R2.CPF_CHEFE IS NOT NULL
GROUP BY R1.CPF, R1.NOME_BANDA;
"""

# Executa a consulta
cursor.execute(query)

# Pega os resultados
resultados = cursor.fetchall()

# Exibe
for nome, qtd in resultados:
    print(f"{nome}: {qtd} subordinados")

# Fecha a conexão
conn.close()