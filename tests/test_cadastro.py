
"""Testes das operações de cadastro."""

from cadastro import CadastroPessoas


def test_cadastrar_pessoa():
    """Confere o cadastro de uma pessoa."""

    cadastro = CadastroPessoas()

    cadastro.cadastrar(
        "Pessoa Teste Cadastro",
        20,
        "cadastro@example.com"
    )

    pessoa = cadastro.buscarPorNome("Pessoa Teste Cadastro")

    assert pessoa is not None
    assert pessoa.getNome() == "Pessoa Teste Cadastro"
    assert pessoa.getIdade() == 20
    assert pessoa.getEmail() == "cadastro@example.com"


def test_buscar_por_nome():
    """Encontra uma pessoa cadastrada."""

    cadastro = CadastroPessoas()

    cadastro.cadastrar(
        "Pessoa Teste Busca",
        22,
        "busca@example.com"
    )

    encontrada = cadastro.buscarPorNome("Pessoa Teste Busca")

    assert encontrada is not None
    assert encontrada.getNome() == "Pessoa Teste Busca"
    assert encontrada.getIdade() == 22
    assert encontrada.getEmail() == "busca@example.com"
