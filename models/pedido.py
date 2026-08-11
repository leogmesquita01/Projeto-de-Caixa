from database.conexao import conectar_banco

def criar_pedido(cliente_id):
    conexao, cursor = conectar_banco()
    
    try:
        query = "INSERT INTO pedidos (cliente_id) VALUES (?)"
        cursor.execute(query, (cliente_id,))
        conexao.commit()
        return cursor.lastrowid
    except Exception as e:
        print(f"Erro ao criar pedido: {e}")
        return None
    finally:
        cursor.close()
        conexao.close()

def adicionar_item_pedido(pedido_id, produto_id, quantidade, preco_unitario):
    conexao, cursor = conectar_banco()
    
    try:
        query = "INSERT INTO itens_pedido (pedido_id, produto_id, quantidade, preco_unitario) VALUES (?, ?, ?, ?)"
        values = (pedido_id, produto_id, quantidade, preco_unitario)
        cursor.execute(query, values)
        conexao.commit()
        return True
    except Exception as e:
        print(f"Erro ao adicionar item ao pedido: {e}")
        return False
    finally:
        cursor.close()
        conexao.close()

def listar_itens_pedido(pedido_id):
    conexao, cursor = conectar_banco()
    
    try:
        query = """
            SELECT ip.id, ip.pedido_id, ip.produto_id, ip.quantidade, ip.preco_unitario, p.nome
            FROM itens_pedido ip
            JOIN produtos p ON ip.produto_id = p.id
            WHERE ip.pedido_id = ?
        """
        cursor.execute(query, (pedido_id,))
        itens = cursor.fetchall()
        return itens
    except Exception as e:  # noqa: BLE001
        print(f"Erro ao listar itens do pedido: {e}")
        return []
    finally:
        cursor.close()
        conexao.close()

def calcular_total_pedido(pedido_id):
    conexao, cursor = conectar_banco()
    
    try:
        query = "SELECT SUM(quantidade * preco_unitario) AS total FROM itens_pedido WHERE pedido_id = ?"
        cursor.execute(query, (pedido_id,))
        total = cursor.fetchone()[0]
        return total if total is not None else 0
    except Exception as e:
        print(f"Erro ao calcular total do pedido: {e}")
        return 0
    finally:
        cursor.close()
        conexao.close()

def listar_pedidos():
    conexao, cursor = conectar_banco()
    
    try:
        query = "SELECT * FROM pedidos"
        cursor.execute(query)
        
        pedidos = cursor.fetchall()
        return pedidos
    except Exception as e:
        print(f"Erro ao listar pedidos: {e}")
        return []
    finally:
        cursor.close()
        conexao.close()

def atualizar_status_pedido(pedido_id, novo_status):
    conexao, cursor = conectar_banco()
    
    try:
        query = "UPDATE pedidos SET status_pedidos = ? WHERE id = ?"
        cursor.execute(query, (novo_status, pedido_id))
        conexao.commit()
        return True
    except Exception as e:
        print(f"Erro ao atualizar status do pedido: {e}")
        return False
    finally:
        cursor.close()
        conexao.close()

def deletar_pedido(id):
    conexao, cursor = conectar_banco()
    
    try:
        query = "DELETE FROM pedidos WHERE id = ?"
        cursor.execute(query, (id,))
        conexao.commit()
        return True
    except Exception as e:
        print(f"Erro ao deletar pedido: {e}")
        return False
    finally:
        cursor.close()
        conexao.close()