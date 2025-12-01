import flet as ft
import sqlite3

def iniciar_banco():
    con = sqlite3.connect("dados.db")
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS contatos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            telefone TEXT
        )
    """)
    con.commit()
    con.close()

def ler_do_banco():
    con = sqlite3.connect("dados.db")
    cur = con.cursor()
    cur.execute("SELECT * FROM contatos")
    resultado = cur.fetchall()
    print(resultado)
    con.close()
    return resultado

def salvar_no_banco(nome, telefone):
    con = sqlite3.connect("dados.db")
    cur = con.cursor()
    cur.execute("INSERT INTO contatos (nome, telefone) VALUES (?, ?)", (nome, telefone))
    con.commit()
    con.close()

def deletar_do_banco(id_contato):
    con = sqlite3.connect("dados.db")
    cur = con.cursor()
    cur.execute("DELETE FROM contatos WHERE id = ?", (id_contato,))
    con.commit()
    con.close()

def main(page: ft.Page):
    page.title = "Minha Agenda SQLite"
    page.window_width = 400
    page.window_height = 600

    iniciar_banco()

    nome_input = ft.TextField(label="Nome", hint_text="Digite o nome")
    telefone_input = ft.TextField(label="Telefone", hint_text="Digite o número")

    lista_contatos = ft.Column()

    def carregar_dados():
        lista_contatos.controls.clear()

        dados = ler_do_banco()

        for contato in dados:
            id_db = contato[0]
            nome_db = contato[1]
            tel_db = contato[2]

            linha = ft.Row(
                controls=[
                    ft.Text(f"{nome_db} \n{tel_db}", size=16, expand=True),
                    ft.IconButton(
                        icon=ft.icons.DELETE, 
                        icon_color="red",
                        # O data=id_db guarda o ID do banco no botão
                        data=id_db, 
                        on_click=deletar_contato
                    )
                ]
            )
            lista_contatos.controls.append(linha)
        page.update()

    def adicionar_contato(e):
        if nome_input.value:
            salvar_no_banco(nome_input.value,telefone_input.value)
            nome_input.value = ""
            telefone_input.value = ""
            carregar_dados()
        else:
            snack_bar = ft.SnackBar(
                ft.Text("Nome é Obrigatório")
            )
            page.open(snack_bar)
            page.update()
            
    btn_salvar = ft.ElevatedButton("Salvar Contato", on_click=adicionar_contato)

    def deletar_contato(e):
        id_para_deletar = e.control.data
        deletar_do_banco(id_para_deletar)
        carregar_dados()

    page.add(
        ft.Text("Agenda Simples", size=24, weight="bold"),
        nome_input,
        telefone_input,
        btn_salvar,
        ft.Divider(),
        ft.Text("Meus Contatos:", size=20),
        lista_contatos
    )

    carregar_dados()

ft.app(target=main)