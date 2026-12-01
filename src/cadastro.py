
"""Gerenciamento do cadastro de pessoas."""

from pessoa import Pessoa
from pessoa_dao import PessoaDAO


class CadastroPessoas:
    """Mantém e gerencia o conjunto de pessoas cadastradas."""

    def __init__(self):
        self.__dao = PessoaDAO()

    def cadastrar(self, nome, idade, email):
        pessoa = Pessoa(nome, idade, email)
        self.__dao.cadastrar(pessoa)
        return pessoa

    def buscarPorNome(self, nome):
        return self.__dao.buscar_por_nome(nome)

    def listar(self):
        return self.__dao.listar()

    def alterar(self, nome, novo_nome, nova_idade, novo_email):
        alterado = self.__dao.alterar(
            nome,
            novo_nome,
            nova_idade,
            novo_email
        )

        if not alterado:
            return None

        return self.buscarPorNome(novo_nome)
