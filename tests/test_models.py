import unittest
from pathlib import Path

from database import conexao
from database.conexao import iniciar_banco
from models.cliente import (
    atualizar_cliente,
    buscar_cliente_por_id,
    deletar_cliente,
    inserir_cliente,
    listar_clientes,
)
from models.pedido import (
    adicionar_item_pedido,
    atualizar_status_pedido,
    calcular_total_pedido,
    criar_pedido,
    deletar_pedido,
    listar_itens_pedido,
    listar_pedidos,
)
from models.produto import (
    atualizar_produto,
    buscar_produto_por_id,
    deletar_produto,
    diminuir_estoque,
    inserir_produto,
    listar_produtos,
)


class TestModels(unittest.TestCase):
    def setUp(self):
        conexao.NOME_BANCO = "test_banco.db"
        iniciar_banco()

    def tearDown(self):
        caminho_teste = Path(__file__).parent.parent / "database" / "test_banco.db"
        if caminho_teste.exists():
            caminho_teste.unlink()

    def test_crud_cliente(self):
        inserir_cliente("Clara Rayanne","", "clara@gmail.com", "")

        clientes = listar_clientes()
        self.assertEqual(len(clientes), 1)
        self.assertEqual(clientes[0][1], "Clara Rayanne")
        id_cliente = clientes[0][0]

        cliente = buscar_cliente_por_id(id_cliente)
        self.assertIsNotNone(cliente)
        self.assertEqual(cliente[1], "Clara Rayanne")

        atualizar_cliente(id_cliente, "Clara R.", "84 40028922", "clara.r@gmail.com", "Av. Maranguape, 4426")
        cliente_atualizado = buscar_cliente_por_id(id_cliente)
        self.assertEqual(cliente_atualizado[1], "Clara R.")
        self.assertEqual(cliente_atualizado[2], "84 40028922")
        self.assertEqual(cliente_atualizado[3], "clara.r@gmail.com")
        self.assertEqual(cliente_atualizado[4], "Av. Maranguape, 4426")

        deletar_cliente(id_cliente)
        cliente_restantes = listar_clientes()
        self.assertEqual(len(cliente_restantes), 0)

    def test_crud_produto(self):
        inserir_produto("Mouse LogiTech", "Mouse sem fio da LogiTech", 500.00, 15)

        produtos = listar_produtos()
        self.assertEqual(len(produtos), 1)
        self.assertEqual(produtos[0][1], "Mouse LogiTech")
        id_produto = produtos[0][0]

        produto = buscar_produto_por_id(id_produto)
        self.assertIsNotNone(produto)
        self.assertEqual(produto[1], "Mouse LogiTech")

        atualizar_produto(id_produto, "Mouse LogiTech G305", "Mouse LogiTech sem fio", 600.00, 10)
        produto_atualizado = buscar_produto_por_id(id_produto)
        self.assertEqual(produto_atualizado[1], "Mouse LogiTech G305")
        self.assertEqual(produto_atualizado[2], "Mouse LogiTech sem fio")
        self.assertEqual(produto_atualizado[3], 600.00)
        self.assertEqual(produto_atualizado[4], 10)

        diminuir_estoque(id_produto, 3)
        produto_diminuido = buscar_produto_por_id(id_produto)
        self.assertEqual(produto_diminuido[4], 7)

        deletar_produto(id_produto)
        produtos_restantes = listar_produtos()
        self.assertEqual(len(produtos_restantes), 0)

    def test_crud_pedido_e_itens(self):
        inserir_cliente("Clara Rayanne","", "clara@gmail.com", "")
        inserir_produto("Mouse LogiTech", "Mouse sem fio da LogiTech", 500.00, 15)

        id_cliente = listar_clientes()[0][0]
        id_produto = listar_produtos()[0][0]

        id_pedido = criar_pedido(id_cliente)
        self.assertIsNotNone(id_pedido)

        sucesso_item = adicionar_item_pedido(id_pedido, id_produto, 2, 500.00)
        self.assertTrue(sucesso_item)

        itens_pedido = listar_itens_pedido(id_pedido)
        self.assertEqual(len(itens_pedido), 1)
        self.assertEqual(itens_pedido[0][3], 2)
        self.assertEqual(itens_pedido[0][4], 500.00)

        total = calcular_total_pedido(id_pedido)
        self.assertEqual(total, 1000.00)

        atualizar_status_pedido(id_pedido, "concluido")
        pedidos = listar_pedidos()
        self.assertEqual(pedidos[0][2], "concluido")

        deletar_pedido(id_pedido)
        pedidos_restantes = listar_pedidos()
        self.assertEqual(len(pedidos_restantes), 0)