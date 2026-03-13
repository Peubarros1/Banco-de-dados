

import sqlite3

conn = sqlite3.connect('projeto.db')
cursor = conn.cursor()

query = """
SELECT p.CPF_PROD, p.NOME
FROM PRODUTOR p
WHERE p.CPF_PROD IN (
    SELECT pr.CPF_PROD
    FROM PRODUZ pr
    JOIN INTERNACIONAL i ON pr.COD_SHOW = i.COD_SHOW
);
"""

cursor.execute(query)

print("\nProdutores que trabalharam em shows internacionais:")
for row in cursor.fetchall():
    print(f"CPF: {row[0]}, Nome: {row[1]}")

conn.close()