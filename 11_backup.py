import sqlite3
import io

conn = sqlite3.connect('projeto.db')

with io.open('projeto_dump.sql', 'w') as f:
    for linha in conn.iterdump():
        f.write('%s\n' %linha)
        
print('Backup realizado com sucesso')
print('Salvo como "projeto_dump.sql". ')

conn.close()