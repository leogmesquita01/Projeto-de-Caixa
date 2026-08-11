from database.conexao import conectar_banco

def inserir_produto(nome, descricao, preco, estoque):
    conexao, cursor = conectar_banco()
    try:
        query = "INSERT INTO produtos (nome, descricao, preco, estoque) VALUES (?, ?, ?, ?)"
        values = (nome, descricao, preco, estoque)
        cursor.execute(query, values)
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()

def listar_produtos():
    conexao, cursor = conectar_banco()

    try:
        query = "SELECT * FROM produtos"
        cursor.execute(query)
        produtos = cursor.fetchall()
    finally:
        cursor.close()
        conexao.close()
    return produtos

def buscar_produto_por_id(id):
    conexao, cursor = conectar_banco()

    try:
        query = "SELECT * FROM produtos WHERE id = ?"
        values = (id,)

        cursor.execute(query, values)
        produto = cursor.fetchone()
    finally:
        cursor.close()
        conexao.close()
    return produto

def atualizar_produto(id_produto, nome, descricao, preco, estoque):
    conexao, cursor = conectar_banco()

    try:
        query = "UPDATE produtos SET nome = ?, descricao = ?, preco = ?, estoque = ? WHERE id = ?"
        values = (nome, descricao, preco, estoque, id_produto)

        cursor.execute(query, values)
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()

def diminuir_estoque(produto_id, quantidade):
    conexao, cursor = conectar_banco()

    try:
        query = "UPDATE produtos SET estoque = estoque - ? WHERE id = ?"
        values = (quantidade, produto_id)

        cursor.execute(query, values)
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()

def deletar_produto(id):
    conexao, cursor = conectar_banco()

    try:
        query = "DELETE FROM produtos WHERE id = ?"
        values = (id,)

        cursor.execute(query, values)
        conexao.commit()
    finally:
        cursor.close()
        conexao.close()