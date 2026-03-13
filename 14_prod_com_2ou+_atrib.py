import sqlite3

conn = sqlite3.connect('projeto.db')
cursor = conn.cursor()

query = """
SELECT DISTINCT P.CPF_PROD, P.NOME
FROM PRODUTOR P
WHERE EXISTS (
    SELECT 1
    FROM PRODUZ PR
    WHERE PR.CPF_PROD = P.CPF_PROD
    GROUP BY PR.COD_SHOW
    HAVING COUNT(DISTINCT PR.PROD_ATRIBUICAO) > 1
);
"""

cursor.execute(query)
resultados = cursor.fetchall()

if resultados:
    print("Produtores com múltiplas atribuições no mesmo show:")
    for cpf, nome in resultados:
        print(f"- {nome} (CPF: {cpf})")
else:
    print("Nenhum produtor possui múltiplas atribuições no mesmo show")

conn.close()