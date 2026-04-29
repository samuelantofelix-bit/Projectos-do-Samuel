import pymysql 



CONFIG_BD = {
    'host' : 'localhost',
    'user' : 'root',
    'password' : '',
    'database' : 'bd_candidatos',
    'charset': 'utf8mb4'
    }
#conexão com bd
def conectar():

    try:
        conexao = pymysql.connect(**CONFIG_BD)
        return conexao
#(**)corresponde ao host,uesr,password,database de CONFIG_BD    
    except Exception as e:
        print(f'Erro ao conectar: {e}')
        return None #em coso de erro vai retornar None

#fechar a bd
def desconectar(conexao):
    if conexao and conexao.open:
        conexao.close()