# Métricas de complexidade (Radon)

Registro das métricas do código em `src/`. Gerado com o Radon (`requirements.txt`).

## Como reproduzir

```bash
radon cc src -s -a    # complexidade ciclomática por função, com média
radon mi src          # índice de manutenibilidade por arquivo
```

Escala da complexidade ciclomática: A (1-5) simples, B (6-10) moderada, C (11-20) alta.
Escala do índice de manutenibilidade: A (acima de 19) boa manutenibilidade.

## Resultado

Data da medição: 28/11/2026

### Complexidade ciclomática

src\cadastro.py
    M 28:4 CadastroPessoas.alterar - A (3)
    C 7:0 CadastroPessoas - A (2)
    M 10:4 CadastroPessoas.__init__ - A (1)
    M 14:4 CadastroPessoas.cadastrar - A (1)
    M 20:4 CadastroPessoas.buscar_por_nome - A (1)
    M 24:4 CadastroPessoas.listar - A (1)
src\conexao.py
    F 10:0 conectar - A (1)
src\main.py
    F 170:0 executar - B (7)
    F 22:0 ler_inteiro - A (5)
    F 123:0 analisar_faixa_etaria - A (4)
    F 135:0 analisar_contato - A (4)
    F 145:0 analisar_email - A (4)
    F 12:0 criar_repositorio - A (3)
    F 88:0 alterar_pessoa - A (3)
    F 109:0 listar_pessoas - A (3)
    F 52:0 cadastrar_pessoa - A (2)
    F 66:0 exibir_pessoa - A (2)
    F 77:0 consultar_pessoa - A (2)
    F 157:0 analisar_pessoa - A (2)
    F 37:0 exibir_menu - A (1)
src\pessoa.py
    C 4:0 Pessoa - A (2)
    M 7:4 Pessoa.__init__ - A (1)
    M 13:4 Pessoa.get_nome - A (1)
    M 17:4 Pessoa.get_idade - A (1)
    M 21:4 Pessoa.get_email - A (1)
    M 25:4 Pessoa.set_nome - A (1)
    M 29:4 Pessoa.set_idade - A (1)
    M 33:4 Pessoa.set_email - A (1)
src\repositorio_pessoas.py
    C 9:0 RepositorioPessoas - A (2)
    M 13:4 RepositorioPessoas.cadastrar - A (1)
    M 17:4 RepositorioPessoas.buscar - A (1)
    M 21:4 RepositorioPessoas.listar - A (1)
    M 25:4 RepositorioPessoas.alterar - A (1)
src\repositorio_pessoas_memoria.py
    C 9:0 RepositorioPessoasMemoria - A (3)
    M 18:4 RepositorioPessoasMemoria.buscar - A (3)
    M 27:4 RepositorioPessoasMemoria.alterar - A (3)
    M 12:4 RepositorioPessoasMemoria.__init__ - A (1)
    M 15:4 RepositorioPessoasMemoria.cadastrar - A (1)
    M 24:4 RepositorioPessoasMemoria.listar - A (1)
src\repositorio_pessoas_mysql.py
    C 11:0 RepositorioPessoasMySQL - A (3)
    M 37:4 RepositorioPessoasMySQL.buscar - A (2)
    M 67:4 RepositorioPessoasMySQL.listar - A (2)
    M 91:4 RepositorioPessoasMySQL.alterar - A (2)
    M 14:4 RepositorioPessoasMySQL.cadastrar - A (1)

44 blocks (classes, functions, methods) analyzed.
Average complexity: A (2.022727272727273)

### Índice de manutenibilidade

src\cadastro.py - A
src\conexao.py - A
src\main.py - A
src\pessoa.py - A
src\repositorio_pessoas.py - A
src\repositorio_pessoas_memoria.py - A
src\repositorio_pessoas_mysql.py - A

