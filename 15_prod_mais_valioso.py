import sqlite3

def encontrar_produtor_maior_valor():
    conn = sqlite3.connect('projeto.db')
    cursor = conn.cursor()
    
    query = """
    SELECT 
        P.NOME AS NOME_PRODUTOR,
        SUM(PA.VALOR) AS VALOR_TOTAL_RECEBIDO
    FROM 
        PRODUTOR P
    JOIN 
        PRODUZ PR ON P.CPF_PROD = PR.CPF_PROD
    JOIN 
        PAGAMENTO PA ON PR.ID_PAG = PA.ID
    GROUP BY 
        P.CPF_PROD, P.NOME
    ORDER BY 
        VALOR_TOTAL_RECEBIDO DESC
    LIMIT 1;
    """
    
    cursor.execute(query)
    resultado = cursor.fetchone()
    
    if resultado:
        nome, valor_total = resultado
        print(f"Produtor que mais recebeu: {nome}")
        print(f"Valor total recebido: R$ {valor_total:,.2f}")
    else:
        print("Nenhum dado de pagamento encontrado")
    
    conn.close()

encontrar_produtor_maior_valor()