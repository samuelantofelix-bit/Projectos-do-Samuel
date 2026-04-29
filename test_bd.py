import pymysql
try:
    conexao = pymysql.connect(
        host='localhost',
        user='root',
        password='',
        charset= 'utf8mb4'
    )

    print('bd ligado OK')
    cursor= conexao.cursor()
    cursor.execute('show DATABASES')
    print('Base de dados encontradas:')
    for bd in cursor:
        print(f'   ´n{bd[0]}')
        conexao.close()

except Exception as e:
    print(f'Erro: {e}')
