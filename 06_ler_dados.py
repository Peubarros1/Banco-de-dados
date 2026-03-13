import sqlite3

conn = sqlite3.connect('projeto.db')
cursor = conn.cursor()

#fazer o select
cursor.execute("""
SELECT * FROM PRODUTOR;        
            
""")

#printar    (fetchall retorna o resultado do select)
for linha in cursor.fetchall():
    print(linha)
    
    
conn.close()