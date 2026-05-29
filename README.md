# Projeto Calculadora - DevOps & Integração Contínua (CI)

Este projeto consiste em uma calculadora simples desenvolvida em **Python**, estruturada seguindo boas práticas de Orientação a Objetos (POO), acompanhada de testes unitários automatizados e configurada com um pipeline de Integração Contínua (CI) através do **GitHub Actions**.

O objetivo deste projeto é demonstrar a aplicação prática de conceitos de DevOps e Integração Contínua, garantindo a qualidade do código através da execução automática de testes antes de qualquer integração (push ou pull request) na branch principal (`main`).

---

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3.12+
- **Framework de Testes:** `unittest` (nativo do Python)
- **Ferramenta de CI/CD:** GitHub Actions (via `.github/workflows/main.yml`)
- **Versionamento:** Git & GitHub

---

## 📂 Estrutura do Projeto

```text
tde_pdo_marcão/
├── .github/
│   └── workflows/
│       └── main.yml        # Configuração da pipeline de CI no GitHub Actions
├── src/
│   ├── __init__.py         # Inicializador do pacote
│   └── calculator.py       # Classe principal com os métodos matemáticos
├── tests/
│   ├── __init__.py         # Inicializador do pacote de testes
│   └── test_calculator.py  # Testes unitários das funções da calculadora
├── .gitignore              # Arquivos ignorados pelo Git
└── README.md               # Este relatório explicativo do projeto
```

---

## ⚙️ Funcionamento do Sistema

### Classe Principal: `Calculator`
Localizada em `src/calculator.py`, a classe possui 4 métodos matemáticos essenciais e um método privado de validação de dados:

1. **`sum(self, a, b)`**: Retorna a soma de dois números.
2. **`subtract(self, a, b)`**: Retorna a subtração do segundo número a partir do primeiro.
3. **`multiply(self, a, b)`**: Retorna a multiplicação de dois números.
4. **`divide(self, a, b)`**: Retorna a divisão do primeiro número pelo segundo. Possui uma validação para impedir a divisão por zero, lançando um erro do tipo `ValueError`.
5. **`_validate_number(self, value)`**: Método privado que garante que os valores fornecidos sejam números (`int` ou `float`). Caso contrário, lança um `TypeError`.

---

## 🧪 Testes Unitários

Os testes unitários estão definidos no arquivo `tests/test_calculator.py` e utilizam a biblioteca padrão `unittest`. Eles cobrem:
- Casos de sucesso para operações com números positivos e negativos.
- Casos de erro, como tentativa de divisão por zero.
- Validação de tipos (verificando se a classe rejeita strings, listas ou valores nulos com um `TypeError`).

### Como Executar os Testes Localmente

Abra o terminal no diretório raiz do projeto e execute o comando abaixo:

```bash
python -m unittest discover -s tests
```

Você verá a saída indicando que todos os 11 testes passaram com sucesso:
```text
...........
----------------------------------------------------------------------
Ran 11 tests in 0.001s

OK
```

---

## 🤖 Automação CI com GitHub Actions

O pipeline está configurado no arquivo `.github/workflows/main.yml`. Ele é executado automaticamente a cada `push` ou `pull_request` direcionado para a branch `main`.

### Etapas do Pipeline:
1. **Checkout do Repositório:** Obtém a versão mais recente do código-fonte.
2. **Configuração do Python:** Define o ambiente virtual com a versão 3.12 do Python.
3. **Instalação de Dependências:** Atualiza o instalador de pacotes `pip` (caso fossem necessárias outras dependências, elas seriam instaladas via `requirements.txt` aqui).
4. **Execução de Testes:** Executa a suíte de testes unitários através do comando `python -m unittest discover -s tests`.

> [!IMPORTANT]
> Se qualquer um dos testes falhar durante a execução, o GitHub Actions marca a execução como **Falha (Failed)** e impede que alterações de código que quebram o sistema sejam mescladas com sucesso, garantindo a integridade do software em produção.

---

## 🧪 Demonstração de Bloqueio por Falha Proposital

Para cumprir a especificação de demonstrar o bloqueio da pipeline, você deve realizar os seguintes passos:

### Passo 1: Inserir a Falha Proposital
Abra o arquivo `tests/test_calculator.py` e altere temporariamente uma asserção para forçar um erro. Por exemplo, altere a linha 10:

```python
# Mude isso:
self.assertEqual(self.calc.sum(2, 3), 5)

# Para isso (Erro proposital):
self.assertEqual(self.calc.sum(2, 3), 99)
```

### Passo 2: Commit e Push do Erro
Envie a alteração para o GitHub:
```bash
git add tests/test_calculator.py
git commit -m "feat: adiciona teste de falha proposital para demonstrar bloqueio do CI"
git push origin main
```
Acesse a aba **Actions** no seu repositório do GitHub. Você verá o pipeline rodar e **falhar** (marcado com um ícone de "X" vermelho), provando que o CI detectou o erro e bloqueou o fluxo correto de integração.

### Passo 3: Correção do Teste
Volte ao arquivo `tests/test_calculator.py`, retorne o valor da asserção ao correto (`5`), e faça o envio novamente:
```bash
git add tests/test_calculator.py
git commit -m "fix: corrige teste para demonstrar execucao com sucesso no CI"
git push origin main
```
Ao acessar novamente a aba **Actions**, você verá que a nova execução terminou com **Sucesso** (marcada com um ícone de verificação verde).

---

## 🚀 Como Visualizar os Resultados

1. Acesse o repositório hospedado no GitHub: **[Link do Repositório](https://github.com/JENER-MILHOMEM/tde_marc-o_pdo)**
2. Clique na aba **Actions** na barra superior do GitHub para ver o histórico completo:
   - A execução que **falhou** (devido ao teste quebrado propositalmente).
   - A execução que **passou com sucesso** (após a correção do teste).
