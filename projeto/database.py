import sqlite3

def conectar():
    return sqlite3.connect("produtosmake.db")

def criar_tabela():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtosmake (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            preco REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()
    
    
def adicionar_produtosmake(nome, preco):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO produtosmake (nome, preco) VALUES (?, ?)", (nome, preco))

    conn.commit()
    conn.close()
    
def listar_produtosmake():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produtosmake")
    listar_produtosmake = cursor.fetchall()

    conn.close()
    return listar_produtosmake

def atualizar_produtosmake(id, novo_nome, novo_preco):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("UPDATE produtosmake SET nome=?, preco=? WHERE id=?", (novo_nome, novo_preco, id))
    
    conn.commit()
    conn.close()
    
def deletar_produtomakes(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM produtosmake WHERE id=?", (id,))

    conn.commit()
    conn.close()



  
