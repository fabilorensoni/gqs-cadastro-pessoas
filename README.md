# Cadastro de Pessoas

Projeto desenvolvido na disciplina de **Gestão da Qualidade de Software**, da UTFPR.

O sistema permite cadastrar, consultar, alterar e listar pessoas, utilizando Python e banco de dados MySQL.

## Objetivo

Aplicar conceitos de qualidade de software durante o desenvolvimento de um projeto evolutivo, utilizando boas práticas de programação, organização, testes e versionamento.

## Funcionalidades

- Cadastro de pessoas.
- Consulta por nome.
- Alteração de dados.
- Listagem de pessoas cadastradas.
- Análise de faixa etária e contato.
- Armazenamento dos dados no MySQL.

## Tecnologias utilizadas

- Python
- MySQL 8.4
- Docker e Docker Compose
- Git e GitHub
- Pytest
- Pylint
- Pre-commit

## Estrutura do projeto

```text
gqs-cadastro-pessoas/
├── infra/
│   └── compose.yaml
├── src/
│   ├── main.py
│   ├── cadastro.py
│   ├── pessoa.py
│   ├── pessoa_dao.py
│   ├── repositorio_pessoas.py
│   └── repositorio_pessoas_memoria.py
├── tests/
│   └── test_cadastro.py
├── .gitignore
├── .pre-commit-config.yaml
├── .pylintrc
├── CONTRIBUTING.md
├── pytest.ini
├── requirements.txt
└── README.md
```

## Instalação

Instale as dependências do projeto:

```bash
python -m pip install -r requirements.txt
```

## Banco de dados

O projeto utiliza MySQL para armazenar os dados das pessoas.

O ambiente possui dois containers:

- Principal: porta 3307.
- Réplica: porta 3308.

Para iniciar os containers:

```bash
docker compose -f infra/compose.yaml up -d
```

Para verificar os containers:

```bash
docker compose -f infra/compose.yaml ps
```

Para encerrar:

```bash
docker compose -f infra/compose.yaml down
```

O banco utilizado pela aplicação é `cadastro`, com a tabela `pessoa`.

A configuração da conexão está no arquivo `src/pessoa_dao.py`.

## Execução do sistema

Na pasta principal do projeto, execute:

```bash
python src/main.py
```

O sistema apresenta um menu com as opções de cadastro, consulta, alteração, listagem e análise de pessoas.

## Testes

Para executar os testes automatizados:

```bash
python -m pytest -v
```

## Qualidade de código

O projeto utiliza ferramentas para verificar a qualidade do código:

**Pylint:**

```bash
python -m pylint src
```

**Pre-commit:**

```bash
pre-commit run --all-files
```

Essas ferramentas auxiliam na identificação de problemas de formatação, organização e qualidade do código.

## Versionamento

O desenvolvimento é acompanhado pelo Git e GitHub, utilizando commits, branches e Pull Requests para registrar e integrar as alterações.

## Autoria

Projeto acadêmico desenvolvido na disciplina de Gestão da Qualidade de Software — UTFPR.
