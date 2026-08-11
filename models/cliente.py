from database.conexao import conectar_banco

def inserir_cliente(nome, telefone, email, endereco):
    conexao, cursor = conectar_banco()

    try:
        query = "INSERT INTO clientes (nome, telefone, email, endereco) VALUES (?, ?, ?, ?)"
        values = (nome, telefone, email, endereco)

        cursor.execute(query, values)
        conexao.commit()
    finally:
        conexao.close()

def listar_clientes():
    conexao, cursor = conectar_banco()

    try:
        query = "SELECT * FROM clientes"
        cursor.execute(query)
        clientes = cursor.fetchall()
    finally:
        conexao.close()
    return clientes

def buscar_cliente_por_id(id):
    conexao, cursor = conectar_banco()

    try:
        query = "SELECT * FROM clientes WHERE id = ?"
        values = (id,)

        cursor.execute(query, values)
        cliente = cursor.fetchone()
    finally:
        conexao.close()
    return cliente

def atualizar_cliente(id_cliente, nome, telefone, email, endereco):
    conexao, cursor = conectar_banco()

    try:
        query = "UPDATE clientes SET nome = ?, telefone = ?, email = ?, endereco = ? WHERE id = ?"
        values = (nome, telefone, email, endereco, id_cliente)

        cursor.execute(query, values)
        conexao.commit()
    finally:
        conexao.close() 

def deletar_cliente(id):
    conexao, cursor = conectar_banco()

    try:
        query = "DELETE FROM clientes WHERE id = ?"
        values = (id,)

        cursor.execute(query, values)
        conexao.commit()
    finally:
        conexao.close()