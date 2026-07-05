# Gerenciador de Tarefas

## Descrição

O Gerenciador de Tarefas é um sistema web desenvolvido em Python utilizando Flask. O objetivo do projeto é permitir o gerenciamento simples de tarefas, aplicando conceitos de Engenharia de Software, metodologias ágeis e controle de qualidade.

---

## Objetivo

Desenvolver um sistema básico de gerenciamento de tarefas utilizando:

- Python
- Flask
- GitHub
- GitHub Actions
- Pytest

---

## Funcionalidades

- Adicionar tarefas
- Listar tarefas
- Excluir tarefas
- Testes automatizados
- Integração contínua com GitHub Actions

---

## Tecnologias Utilizadas

- Python 3
- Flask
- Pytest
- GitHub
- GitHub Actions

---

## Estrutura do Projeto

```
Gerenciador-de-tarefas/
│
├── src/
├── templates/
├── static/
├── tests/
├── docs/
├── .github/
│   └── workflows/
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Metodologia Ágil

Foi utilizada a metodologia Kanban para organizar as atividades do projeto, dividindo-as em:

- A Fazer
- Em Progresso
- Concluído

---

## Controle de Qualidade

Foi implementado um teste automatizado utilizando Pytest.

Os testes são executados automaticamente pelo GitHub Actions sempre que ocorre um Push ou Pull Request.

---

## Mudança de Escopo

Durante o desenvolvimento foi adicionada a funcionalidade de exclusão de tarefas.

Essa mudança foi realizada para melhorar a usabilidade do sistema e permitir um gerenciamento mais eficiente das tarefas cadastradas.

---

## Como executar

1. Ative o ambiente virtual

```
venv\Scripts\activate
```

2. Instale as dependências

```
pip install -r requirements.txt
```

3. Execute o sistema

```
python src/app.py
```

4. Abra o navegador

```
http://127.0.0.1:5000
```

---

## Autor

Clayton França
Curso: Análise e Desenvolvimento de Sistemas