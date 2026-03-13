

import sqlite3

# Conectar ao banco de dados
conn = sqlite3.connect('projeto.db')
cursor = conn.cursor()

# Subconsulta simples: Representantes com vendas acima da média
query = """
SELECT r.CPF, r.NOME_BANDA, v.VALOR
FROM REPRESENTANTE r
JOIN VENDE v ON r.CPF = v.CPF
WHERE v.VALOR > (SELECT AVG(VALOR) FROM VENDE)
ORDER BY v.VALOR DESC;
"""

# Executar a consulta
cursor.execute(query)

# Recuperar e mostrar os resultados
print("Representantes com vendas acima da média:")
print("CPF\t\tNome da Banda\tValor")
for row in cursor.fetchall():
    print(f"{row[0]}\t{row[1]}\tR${row[2]:.2f}")

# Fechar a conexão
conn.close()