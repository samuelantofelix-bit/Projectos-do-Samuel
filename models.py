#este arquivo faz as operacoes de CRUD na classe candidato

from bd_connect import conectar, desconectar

class Candidato:

    def __init__(self, nome, email, telefone, vaga, experiencia):

        self.nome = nome
        self.email = email
        self.telefone = telefone
        self.vaga = vaga
        self.experiencia = experiencia

#salvar candidato

    def salvar(self):
        conexao = conectar()
        if not conexao:
            return False #caso nao consiga conectar
        
        try:
            cursor = conexao.cursor()
            sql = ''' INSERT INTO candidatos (nome, email, telefone,
              vaga, ano_experiencia) VALUES (%s, %s,%s,%s,%s) '''
            
            valores = (self.nome, self.email, self.telefone, self.vaga, self.experiencia)
            cursor.execute(sql, valores)

            conexao.commit() #confirma os arquivos gravados
            return True
        except Exception as e:
            print(f'Erro ao salvar candidato {e}')
            return False
        
        finally:
            desconectar(conexao) #fechar a conexao

    @staticmethod

    def listar_todos(): #ler candidatos na bd

        conexao = conectar()
        if not conexao:
            return []
        
        try:
            cursor = conexao.cursor()
            cursor.execute('SELECT * FROM candidatos ORDER BY nome')
            return cursor.fetchall() #aqi retorna lista em tuplas
        
        except Exception as e:
            print(f'Erro ao listar candidatos: {e}')
            return []
        
        finally:
            desconectar(conexao)

    #atualizar candidato

    @staticmethod #não usa self

    def atualizar(id_candidato, nome, email, telefone, vaga, experiencia):
        conexao = conectar()

        if not conexao:
            return False
        
        try:
            cursor = conexao.cursor()
            sql = ''' UPDATE candidatos SET nome=%s, email=%s, telefone=%s, vaga=%s, experiencia=%s WHERE id=%s'''

            cursor.execute(sql,(nome, email, telefone, vaga, experiencia, id_candidato))
            conexao.commit()
            return True
        
        except Exception as e:
            print(f'Erro ao atualizar candidato: {e}')
            return False
        
        finally: 
            desconectar(conexao)

    #apagar
    @staticmethod

    def execluir(id_candidato):
        conexao = conectar()
        if not conexao:
            return False
        
        try:
            cursor = conexao.cursor()
            cursor.execute('DELETE FROM candidatos WHERE id=%s',(id_candidato,))
            conexao.commit()
            return True
        
        except Exception as e:
            print(f'Erro ao Excluir: {e}')
            return False
        
        finally:
            desconectar(conexao)



        
    