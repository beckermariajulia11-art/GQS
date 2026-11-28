"""Testes das funcoes de entrada, analise e escolha do repositorio do menu."""

import pytest

import main
from cadastro import CadastroPessoas
from repositorio_pessoas_memoria import RepositorioPessoasMemoria
from repositorio_pessoas_mysql import RepositorioPessoasMySQL


def simular_entradas(monkeypatch, respostas):
    """Faz input() devolver, em ordem, as respostas informadas."""
    iterador = iter(respostas)
    monkeypatch.setattr("builtins.input", lambda _mensagem="": next(iterador))


@pytest.mark.parametrize(
    "idade, esperado",
    [(5, "Crianca"), (12, "Adolescente"), (17, "Adolescente"),
     (18, "Adulto"), (59, "Adulto"), (60, "Idoso")],
)
def test_analisar_faixa_etaria(capsys, idade, esperado):
    """Confere os limites de cada faixa etaria."""
    main.analisar_faixa_etaria(idade)
    assert capsys.readouterr().out.strip() == "Faixa etaria: " + esperado


@pytest.mark.parametrize(
    "idade, email, esperado",
    [(20, "ana@exemplo.com", "Contato: completo"),
     (20, "ana-sem-arroba", "Contato: e-mail invalido"),
     (10, "ana@exemplo.com", "Contato: menor de idade")],
)
def test_analisar_contato(capsys, idade, email, esperado):
    """Confere as tres situacoes de contato."""
    main.analisar_contato(idade, email)
    assert capsys.readouterr().out.strip() == esperado


@pytest.mark.parametrize(
    "email, esperado",
    [("ana@gmail.com", "Provedor: Gmail"),
     ("ana@outlook.com", "Provedor: Outlook"),
     ("ana@uol.com.br", "Provedor: Outro"),
     ("ana-sem-arroba", "E-mail invalido")],
)
def test_analisar_email(capsys, email, esperado):
    """Confere o provedor identificado a partir do e-mail."""
    main.analisar_email(email)
    assert capsys.readouterr().out.strip() == esperado


def test_ler_inteiro_repete_ate_valor_valido(monkeypatch, capsys):
    """Texto e valores abaixo do minimo sao recusados ate chegar um valido."""
    simular_entradas(monkeypatch, ["abc", "", "-3", "42"])
    assert main.ler_inteiro("Idade: ", 0) == 42
    assert "Valor invalido" in capsys.readouterr().out


def test_alterar_pessoa_exibe_dados_novos(monkeypatch, capsys):
    """Apos alterar, o menu mostra os dados novos e nao os antigos."""
    cadastro = CadastroPessoas(RepositorioPessoasMemoria())
    cadastro.cadastrar("Ana", 20, "ana@exemplo.com")
    simular_entradas(monkeypatch, ["Ana", "Ana Maria", "21", "am@exemplo.com"])

    main.alterar_pessoa(cadastro)

    saida = capsys.readouterr().out
    assert "Pessoa alterada com sucesso!" in saida
    assert "Nome: Ana Maria" in saida
    assert "Idade: 21" in saida


def test_criar_repositorio_padrao_e_memoria(monkeypatch):
    """Sem REPOSITORIO definido, os dados ficam em memoria."""
    monkeypatch.delenv("REPOSITORIO", raising=False)
    assert isinstance(main.criar_repositorio(), RepositorioPessoasMemoria)


def test_criar_repositorio_mysql(monkeypatch):
    """REPOSITORIO=mysql escolhe o repositorio MySQL."""
    monkeypatch.setenv("REPOSITORIO", "mysql")
    assert isinstance(main.criar_repositorio(), RepositorioPessoasMySQL)


def test_criar_repositorio_invalido(monkeypatch):
    """Um valor desconhecido gera erro explicativo."""
    monkeypatch.setenv("REPOSITORIO", "arquivo")
    with pytest.raises(ValueError):
        main.criar_repositorio()
