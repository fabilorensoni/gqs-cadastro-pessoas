
"""Acesso aos dados de pessoas no MySQL."""

import mysql.connector
from pessoa import Pessoa


class PessoaDAO:
    """Responsável pelas operações no banco de dados."""

    def conectar(self):
        return mysql.connector.connect(
            host="localhost",
            port=3307,
            user="root",
            password="root_lab_2026",
            database="cadastro"
        )

    def cadastrar(self, pessoa):
        conexao = self.conectar()
        cursor = conexao.cursor()

        sql = """
            INSERT INTO pessoa (nome, idade, email)
            VALUES (%s, %s, %s)
        """

        valores = (
            pessoa.getNome(),
            pessoa.getIdade(),
            pessoa.getEmail()
        )

        cursor.execute(sql, valores)
        conexao.commit()

        cursor.close()
        conexao.close()

    def buscar_por_nome(self, nome):
        conexao = self.conectar()
        cursor = conexao.cursor()

        sql = """
            SELECT nome, idade, email
            FROM pessoa
            WHERE nome = %s
        """

        cursor.execute(sql, (nome,))
        resultados = cursor.fetchall()

        cursor.close()
        conexao.close()

        if resultados:
            resultado = resultados[0]

            return Pessoa(
                resultado[0],
                resultado[1],
                resultado[2]
            )

        return None

    def listar(self):
        conexao = self.conectar()
        cursor = conexao.cursor()

        cursor.execute(
            "SELECT nome, idade, email FROM pessoa"
        )

        resultados = cursor.fetchall()
        pessoas = []

        for resultado in resultados:
            pessoas.append(
                Pessoa(
                    resultado[0],
                    resultado[1],
                    resultado[2]
                )
            )

        cursor.close()
        conexao.close()

        return pessoas

    def alterar(self, nome, novo_nome, nova_idade, novo_email):
        conexao = self.conectar()
        cursor = conexao.cursor()

        sql = """
            UPDATE pessoa
            SET nome = %s, idade = %s, email = %s
            WHERE nome = %s
        """

        valores = (
            novo_nome,
            nova_idade,
            novo_email,
            nome
        )

        cursor.execute(sql, valores)
        conexao.commit()

        alterado = cursor.rowcount > 0

        cursor.close()
        conexao.close()

        return alterado
