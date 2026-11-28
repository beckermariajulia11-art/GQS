# Contribuindo com o projeto Cadastro de Pessoas

## Preparação do ambiente

```bash
git clone https://github.com/beckermariajulia11-art/GQS.git
cd GQS
python -m venv .venv
.venv\Scripts\Activate.ps1        # Windows (PowerShell); Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env              # Windows: copy .env.example .env
pre-commit install
```

Nunca versione o `.env` nem senhas: use apenas o `.env.example` com valores de exemplo.

## Convenções de código

O projeto segue as regras de nomenclatura do arquivo `.pylintrc`.

* Funções, métodos, variáveis e argumentos: `snake_case`.
* Classes: `PascalCase`.
* Constantes: `UPPER_CASE`.
* Indentação com 4 espaços e linhas de, no máximo, 100 caracteres.
* Todo módulo, classe e função deve ter docstring.
* O código deve priorizar legibilidade e simplicidade.

## Ferramentas de qualidade

### Pylint (análise estática)

```bash
python -m pylint --rcfile=.pylintrc src tests
```

A pontuação esperada é **10.00/10.00**. Os apontamentos devem ser analisados antes de
corrigir: não se altera o código apenas para aumentar a nota sem entender o significado
do apontamento.

### Radon (métricas e complexidade)

```bash
radon cc src -s -a    # complexidade ciclomática (meta: funções com nota A ou B)
radon mi src          # índice de manutenibilidade
```

Registre os resultados relevantes em `documentos/metricas.md`. Funções com complexidade
alta devem ser refatoradas em funções menores.

### PyTest (testes automatizados)

```bash
pytest                        # todos os testes
pytest -m "not integracao"    # sem os testes que dependem do MySQL
```

Os testes de integração precisam do MySQL ligado (veja o README) e são ignorados
automaticamente quando o banco não está disponível. Toda funcionalidade nova ou correção
deve vir acompanhada de testes.

### pre-commit (hooks)

Depois de `pre-commit install`, a cada `git commit` rodam o Pylint e o PyTest. O commit só é
concluído se ambos passarem. Para rodar manualmente: `pre-commit run --all-files`.

## Docker e MySQL

```bash
docker compose --env-file .env -f infra/compose.yaml up -d
```

Detalhes de configuração estão no README. Alterações no esquema do banco devem ser feitas
em `infra/init.sql`.

## Commits

Os commits devem ser pequenos, objetivos e representar uma alteração real. Use o padrão:

```text
tipo: descrição da alteração
```

Tipos utilizados:

* `feat`: nova funcionalidade.
* `fix`: correção de problema.
* `refactor`: mudança interna sem alterar o comportamento.
* `test`: criação ou ajuste de testes.
* `docs`: documentação.
* `chore`: configuração, dependências, infraestrutura e manutenção.

Exemplos:

```text
feat: adiciona consulta de pessoas
fix: corrige exibicao dos dados apos alterar pessoa
refactor: divide avaliacao do cadastro em funcoes
test: adiciona testes das analises de pessoa
docs: atualiza orientacoes de contribuicao
chore: configura mysql com docker compose
```

Não crie commits artificiais e não misture alterações não relacionadas no mesmo commit.

## Branches e Pull Requests

* A `main` contém sempre uma versão que executa e passa nos testes.
* Cada alteração é feita em uma branch própria, a partir da `main`, com nome no formato
  `tipo/descricao-curta` (por exemplo `feat/escolha-repositorio` ou `docs/readme`).
* Para colaborar a partir do repositório de outra pessoa: faça um **fork**, crie a branch,
  faça os commits, envie para o seu fork e abra um **Pull Request**.
* O Pull Request deve explicar o que mudou e por quê, e ser **revisado** antes do merge.
  Quem revisa pode comentar, pedir ajustes ou aprovar.

Fluxo resumido:

```bash
git switch main
git pull
git switch -c tipo/descricao-curta
# ... altere os arquivos ...
git add <arquivos>
git commit -m "tipo: descrição"
git push -u origin tipo/descricao-curta
# abra o Pull Request no GitHub, aguarde a revisão e faça o merge
```

## Antes de integrar uma alteração

1. Confira as mudanças com `git status` e `git diff`.
2. Rode `python -m pylint --rcfile=.pylintrc src tests` e corrija os apontamentos relevantes.
3. Rode `pytest` e confirme que os testes passam.
4. Atualize o README ou este guia, se a alteração mudar o uso do projeto.
5. Abra o Pull Request com uma descrição clara.
