import tkinter as tk
from tkinter import ttk, messagebox
from models import Candidato
 # importa a classe em models

class AppCandidatos: #isso represeta a janela principal do sistema
    def __init__(self, root): #root é o obecto tk passado em if___name__
        self.root = root
        self.root.title('Sistema de Candidatos VAGAS DE EMPREGO')
        self.root.geometry('900x620')
        self.root.resizable(True, True) #serve para redimensionar a tela
        self.root.configure(bg='#1A237E')

        #variavel que guarda id do candidato selcionado
        self.id_selecionado = None

        #chamar o método q constroem a interface
        self._criar_cabecalho()
        self._criar_formulario()
        self._criar_botoes()
        self._criar_tabela()

        #carregar os dados ao iniciar
        self.carregar_tabela()

    #criarndo p cabeçalho da janela

    def _criar_cabecalho(self): #criar uma faixa para o titulo
        #frame é a caixa que agrupa widgets

        frame_topo = tk.Frame(self.root, bg='#1A237E', pady =10)
        frame_topo.pack(fill='x')#ocupa a largura

        tk.Label(
            frame_topo,
            text='Sistema de Cadastro de Candidatos',
            font=('Halvetica', 18, 'bold'),
            fg='white',
            bg='#1A237E'
        ).pack()

        tk.Label(
            frame_topo,
            text='Gerencie Ccandidatos a Vagas de Emprego',
            font=('Helvetica',10),
            fg='#90CAF9', 
            bg='#1A237E'
        ).pack()

    #formulaio de cadastro

    def _criar_formulario(self):
        #campo de entrada ENTRY
        frame_from = tk.Frame(self.root, bg='white', padx=15, pady=10)
        frame_from.pack(fill='x', padx=10, pady=(5,0))

        #titulo

        tk.Label(
                frame_from, 
                text='Dados do Candidato',
                font=('Helvetica', 11, 'bold'),
                fg='#1A237E', bg='white').grid(
                row=0, column=0, columnspan=6, sticky='w', pady=(0,8)
                 )
        
        self.var_nome = tk.StringVar()
        self.var_email = tk.StringVar()
        self.var_telefone = tk.StringVar()
        self.var_vaga = tk.StringVar()
        self.var_exp = tk.StringVar(value='0')


        self._campo(frame_from, 'Nome Completo *', self.var_nome, 1, 0)
        self._campo(frame_from, 'E-mail *', self.var_email, 1, 2)

        self.var_telefone = tk.StringVar()
        self.var_vaga = tk.StringVar()
        self._campo(frame_from, 'Telefone', self.var_telefone, 2, 0)

        #combobox para vaga

        tk.Label(frame_from, text='Vaga Desejada *',
                 font=('Helvetica', 9, 'bold'),
                 fg='#424242', bg='white').grid(
                     row=2, column=2, sticky='w', padx=(10,0))
        
        Vagas_disponivaies =[
            'Redes','Dev python', 'Bda Mysql', 
            'TI','Analista de Dados'
        ]

        self.combo_vaga = ttk.Combobox(
            frame_from,
            textvariable = self.var_vaga,
            values=Vagas_disponivaies, 
            state='readonly', #a escolha so e feita na lista
            width=22

        )

        self.combo_vaga.grid(row=2, column=3, sticky='ew', padx=(5,10))
        #Experiencia

        self.var_exp= tk.StringVar(value='0')
        self._campo(frame_from, 'Anos de Experiencia', self.var_exp, 3,0)

    def _campo(self, frame, rotulo, variavel, linha,coluna):
        #este metodo, cria uma label entry de uma vez. isso para n repetir para cada campo
        tk.Label(frame, text=rotulo,
                    font=('Helvetica', 9, 'bold'),
                    fg='#424242',bg='white').grid(
                        row=linha, column=coluna, sticky='w',padx=(10,0), pady=3)
        
        


        entry = ttk.Entry(frame, textvariable=variavel, width=25)
        entry.grid(row=linha, column=coluna+1, sticky='we', padx=(5,10), pady=3)
        return entry
        
        #botão

    def _criar_botoes(self):

        frame_btn = tk.Frame(self.root,bg='#E3F2FD', pady=8)
        frame_btn.pack(fill='x', padx=10)

        #cada um dos botõs , chama um método

        botoes = [
            ('Salvar', '#2E7D32', self.salvar_candidato),
            ('Atualizar', '#1565C0', self.atualizar_candidato),
            ('Excluir', '#C62828', self.excluir_candidato),
            ('Limpar', '#546E7A', self.limpar_campo),
        ]

        for texto, cor, funcao in botoes:
            tk.Button(
                frame_btn,
                text=texto,
                bg=cor, #cor do fundo
                fg='white', #cor do texto
                font=('Helvetica', 10, 'bold'),
                padx=14, pady=6,
                relief='flat', #sem bordas elevadas
                cursor='hand2', #cursor ao passar
                command=funcao #funcao chamada ao clicar

            ).pack(side='left', padx=6)

    #tabela que exibe os candidatos cadastrados
    def _criar_tabela(self):
        frame_tab = tk.Frame(self.root, bg='white')
        frame_tab.pack(fill='both', expand=True, padx=10,pady=(5,10))

        tk.Label(frame_tab, text='Candidatos Cadastrados',
                 font=('Helvetica', 11, 'bold'),
                 fg='#1A237E', bg='white').pack(anchor='w', pady=5, padx=5)
        
        colunas = ('ID', 'Nome', 'E-mail', 'Telefone', 'Vaga', 'Exp.')
        self.tabela = ttk.Treeview(
            frame_tab,
            columns=colunas,
            show='headings', #mostra apenas o cabeçalho
            height=10 #nº de linhas visíveis
        )

        #difinicao do titulo e largura de cada coluna

        larguras={'ID':40, 'Nome':180, 'E-mail':190, 'Telefone':110, 'Vaga':140, 'Exp.':50}
        for col in colunas:
            self.tabela.heading(col, text=col) #titulo do cabeçahlo
            self.tabela.column(col, width=larguras[col], anchor='center')
            #barra de rolagem vertical

            scroll = ttk.Scrollbar(frame_tab,
                                   orient='vertical',
                                   command=self.tabela.yview)
            self.tabela.configure(yscrollcommand=scroll.set)
            self.tabela.pack(side='left', fill='both', expand=True)
            scroll.pack(side='right',fill='y')

            #selecionar linha ao clicar

            self.tabela.bind('&lt; &lt; TreeviewSelect&gt;&gt;',self.selecionar_linha)

    #Lógica do botao

    def salvar_candidato(self):
        nome = self.var_nome.get().strip()
        email = self.var_email.get().strip()

        #campos obrigatórios

        if not nome or not email or not self.var_vaga.get():
            messagebox.showwarning('Atenção!!!!', 'Nome , email e vaga, são obrigatórios!')
            return
        
        try:
            exp = int(self.var_exp.get())#só permite nº
        except ValueError:
            messagebox.showerror('Erro', 'Experiência deve ser um intero.')
            return
        
        #riar o método candidato e salvar
        c= Candidato(nome, email, self.var_telefone.get(),
                     self.var_vaga.get(), exp )
        
        if c.salvar():
            messagebox.showinfo('Sucesso','Candidato salvo com sucesso!')

            self.limpar_campos()
            self.carregar_tabela()#atualizar a tela
        else:
            messagebox.showerror('Erro', 'Não foi possível salvar, verefica o email.')

    def atualizar_candidato(self):
        if not self.id_selecionado:
            messagebox.showwarning('Atenção!!', 'selecione um candidato na tabela!')
            return
        
        try:
            exp = int(self.var_exp.get())
        except ValueError:
            messagebox.showerror('Erro', 'Experiência deve ser um número inteiro!')
            return
        
        ok = Candidato.atualizar(
            self.id_selecionado,
            self.var_nome.get(), self.var_email.get(),
            self.var_telefone.get(), self.var_vaga.get(), exp
        )

        if ok:
            messagebox.showinfo('Candidato atualizado com sucesso!')
            self.limpar_campo()
            self.carregar_tabela()
    
    def excluir_candidato(self):
        if not self.id_selecionado:
            messagebox.showwarning('Selecione um candidato na tela!')
            return
        confirmar = messagebox.askyesno('Tem a certeza que deseja excluir esse candidato?')

        if confirmar:
            Candidato.excluir(self.id_selecionado)
            self.limpar_campos()
            self.carregar_tabela()

    def carregar_tabela(self):
        #limpar a tabela e carregar os candidatos
        #remove todas as linhas 

        for item in self.tabela.get_children():
            self.tabela.delete(item)

        #busca os dados e insere uma por uma
        for linha in Candidato.listar_todos():
            self.tabela.insert('', 'end', values=(
                linha[0], #id
                linha[1],#nome
                linha[2],#email
                linha[3] or '', #telefone pode ser vaziu
                linha[4], #vaga
                f'{linha[5]} ano(s)'#exp
            ))

    def selecionar_linha(self, event):
        #preencher o form com os dados selecionados
        selecionado= self.tabela.focus()#elemento em foco
        if not selecionado:
            return
        
        valores = self.tabela.item(selecionado, 'values')


        self.id_selecionado = valores[0]#guarda o id
        self.var_nome.set(valores[1])
        self.var_email.set(valores[2])
        self.var_telefone.set(valores[3])
        self.var_vaga.set(valores[4])
        #remove o ano e deixa o nº
        self.var_exp,set([5].replace('ano(s)', ''))

    def limpar_campo(self):
        #limpa todos os campos do form

        self.id_selecionado = None
        self.var_nome.set('')
        self.var_email.set('')
        self.var_telefone.set('')
        self.var_vaga.set('')
        self.var_exp.set('0')

#programa

if __name__=='__main__':

    root = tk.Tk()
    app = AppCandidatos(root) #criação do object da nossa aplicação

    root.mainloop()


