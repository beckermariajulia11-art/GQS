# Cadastro de Pessoas

Projeto Integrador da disciplina **Gestão da Qualidade de Software** (2026/2).
Sistema de cadastro de pessoas em Python, evoluído ao longo do semestre com práticas de
qualidade de software: modularização, orientação a objetos, métricas, análise estática,
testes automatizados, persistência em MySQL com Docker e controle de versão com Git/GitHub.

**Autora:** Maria Julia Becker

## Funcionalidades

Menu de terminal com:

1. Cadastrar pessoa (nome, idade, e-mail)
2. Consultar pessoa pelo nome
3. Alterar os dados de uma pessoa
4. Listar todas as pessoas
5. Analisar uma pessoa (faixa etária, provedor de e-mail e situação do contato)
6. Sair

Os dados podem ficar **em memória** (somem ao fechar o programa) ou em um banco **MySQL**
(persistem), conforme a variável `REPOSITORIO` do arquivo `.env`.

## Organização do projeto

```text
.
├── src/
│   ├── main.py                        # menu e ponto de entrada
│   ├── pessoa.py                      # classe Pessoa
│   ├── cadastro.py                    # regras do cadastro (CadastroPessoas)
│   ├── repositorio_pessoas.py         # contrato de persistência (interface)
│   ├── repositorio_pessoas_memoria.py # persistência em lista
│   ├── repositorio_pessoas_mysql.py   # persistência em MySQL (papel de DAO)
│   └── conexao.py                     # conexão com o MySQL (lê o .env)
├── tests/                             # testes automatizados (PyTest)
├── infra/
│   ├── compose.yaml                   # Docker Compose (MySQL)
│   └── init.sql                       # criação da tabela pessoa
├── documentos/                        # checklist de inspeção e métricas
├── .env.example                       # modelo de configuração
├── .pylintrc                          # regras do Pylint
├── .pre-commit-config.yaml            # hooks de pre-commit
├── pytest.ini                         # configuração do PyTest
├── requirements.txt                   # dependências
├── CONTRIBUTING.md                    # guia de contribuição
└── README.md
```

**Arquitetura:** `CadastroPessoas` contém as regras do cadastro e delega o armazenamento a um
repositório que segue o contrato `RepositorioPessoas`. As classes `RepositorioPessoasMemoria` e
`RepositorioPessoasMySQL` implementam esse contrato; a segunda cumpre o papel de **DAO**
(acesso a dados), isolando o SQL do restante do sistema.

## Tecnologias e requisitos

- Python 3.10 ou superior (desenvolvido com Python 3.14)
- Git e GitHub
- Docker e Docker Compose (apenas para usar o MySQL)
- Pylint, Radon, PyTest, pre-commit, mysql-connector-python e python-dotenv
  (todos em `requirements.txt`)

## Instalação

```bash
git clone https://github.com/beckermariajulia11-art/GQS.git
cd GQS

python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env        # Windows: copy .env.example .env
```

Edite o `.env` e troque `DB_PASSWORD` por uma senha sua. O `.env` não é versionado.

## Executar o Cadastro de Pessoas

Com `REPOSITORIO=memoria` no `.env` (padrão), não é preciso banco:

```bash
python src/main.py
```

## Docker e MySQL

1. No `.env`, defina `DB_PASSWORD` e troque para `REPOSITORIO=mysql`.
2. Suba o banco (a partir da raiz do projeto):

   ```bash
   docker compose --env-file .env -f infra/compose.yaml up -d
   docker compose --env-file .env -f infra/compose.yaml ps
   ```

   Na primeira vez, o MySQL executa `infra/init.sql` e cria a tabela `pessoa`.
   O banco principal fica em `127.0.0.1:3307`.
3. Execute o programa: `python src/main.py`
4. Para desligar: `docker compose --env-file .env -f infra/compose.yaml down`
   (acrescente `-v` para apagar também os dados e recriar a tabela do zero).

## Testes automatizados

```bash
pytest
```

Os testes de integração (`tests/test_conexao.py` e `tests/test_repositorio_pessoas_mysql.py`)
precisam do MySQL ligado; sem ele, são ignorados e os demais testes seguem normalmente.
Para rodar só os testes sem banco: `pytest -m "not integracao"`.

## Práticas de qualidade

| Prática | Ferramenta | Como usar |
|---|---|---|
| Análise estática e padronização | Pylint (`.pylintrc`) | `python -m pylint src tests` |
| Métricas e complexidade | Radon | `radon cc src -s -a` e `radon mi src` |
| Testes automatizados | PyTest | `pytest` |
| Prevenção de defeitos | pre-commit | `pre-commit install` (roda Pylint e PyTest a cada commit) |
| Controle de versão | Git e GitHub | branches, Pull Requests e commits no padrão `tipo: descrição` |

Os resultados das métricas estão em `documentos/metricas.md` e o checklist de inspeção em
`documentos/checklist-inspecao.md`. As regras de colaboração estão em
[CONTRIBUTING.md](CONTRIBUTING.md).
