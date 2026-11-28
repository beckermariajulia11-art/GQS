"""Configuracao compartilhada dos testes."""

import pytest
from mysql.connector import Error

from conexao import conectar

ARQUIVOS_DE_INTEGRACAO = ("test_conexao.py", "test_repositorio_pessoas_mysql.py")


def _banco_disponivel():
    """Informa se e possivel conectar ao MySQL configurado no .env."""
    try:
        conectar().close()
    except (Error, OSError):
        return False
    return True


def pytest_collection_modifyitems(items):
    """Marca os testes de integracao e os ignora quando o MySQL nao responde."""
    disponivel = None
    for item in items:
        if item.path.name in ARQUIVOS_DE_INTEGRACAO:
            item.add_marker(pytest.mark.integracao)
            if disponivel is None:
                disponivel = _banco_disponivel()
            if not disponivel:
                item.add_marker(
                    pytest.mark.skip(reason="MySQL indisponivel (suba o Docker)")
                )
