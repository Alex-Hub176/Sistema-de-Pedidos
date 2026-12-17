from database.conexao import conectar
from services.produto_service import ProdutoService

SERVICE_PRODUTO = ProdutoService()
def conexao_e_cursor(id_novo):
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT nome, preco, estoque FROM produtos WHERE id = %s", (id_novo,))
    linha = cur.fetchone()
    cur.close()
    con.close()
    return linha

    

def test_adicionar_produto_no_banco():
    service = ProdutoService()
    id_novo = service.inserir_produto("Produto Teste", 10.0, 10)

    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT nome, preco, estoque FROM produtos WHERE id = %s", (id_novo[0],))
    linha = cur.fetchone()
    cur.close()
    con.close()

    assert linha == ("Produto Teste", 10.0, 10)


def test_atualizar_produto_no_banco():
    id_novo = SERVICE_PRODUTO.inserir_produto("Produto Teste", 10.0, 10)
    id_novo = id_novo[0]

    SERVICE_PRODUTO.atualizar_produto(id_novo, "nome", "Produto Novo")
    SERVICE_PRODUTO.atualizar_produto(id_novo, "preco", 20.0)
    SERVICE_PRODUTO.atualizar_produto(id_novo, "estoque", 20)
    

    linha = conexao_e_cursor(id_novo)
    assert linha == ("Produto Novo", 20.0, 20)


def test_deletar_produto_no_banco():
    id_novo = SERVICE_PRODUTO.inserir_produto("Produto Teste", 10.0, 10)
    id_novo = id_novo[0]

    SERVICE_PRODUTO.deletar_produto(id_novo)

    linha = conexao_e_cursor(id_novo)
    assert linha == None


def test_consultar_produto_no_banco():
    id_novo = SERVICE_PRODUTO.inserir_produto("Produto Teste", 10.0, 10)

    linha = SERVICE_PRODUTO.consultar_produto(id_novo[0])[0]

    assert linha == (id_novo[0], "Produto Teste", 10.0, 10)

