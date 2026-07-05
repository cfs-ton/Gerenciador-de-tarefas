# 🗂️ Gerenciador de Tarefas - TechFlow Solutions

## 📌 Descrição do Projeto

O Gerenciador de Tarefas é um sistema web desenvolvido em Python com Flask, cujo objetivo é simular um ambiente real de desenvolvimento ágil utilizando boas práticas de Engenharia de Software.

O sistema permite o gerenciamento básico de tarefas com operações de CRUD (Criar, Ler, Atualizar e Excluir), além de integração com ferramentas de versionamento, testes automatizados e integração contínua.

---

## 🎯 Objetivo

Desenvolver um sistema funcional de gerenciamento de tarefas aplicando conceitos de:

- Python
- Flask
- Git e GitHub
- GitHub Actions (CI/CD)
- Pytest (testes automatizados)
- Metodologias Ágeis (Kanban)

---

## ⚙️ Funcionalidades

- Criar tarefas
- Listar tarefas
- Excluir tarefas
- Execução de testes automatizados
- Pipeline de integração contínua (CI/CD)

---

## 🧱 Estrutura do Projeto


Gerenciador-de-tarefas/
│
├── src/ # Código principal da aplicação
├── templates/ # Interface web (HTML)
├── static/ # Arquivos estáticos
├── tests/ # Testes automatizados
├── docs/ # Documentação
├── .github/ # GitHub Actions (CI/CD)
├── README.md
├── requirements.txt
└── .gitignore


---

## 📊 Metodologia Ágil

O projeto foi organizado utilizando Kanban, separando as atividades em:

- A Fazer
- Em Progresso
- Concluído

---

## 🧪 Controle de Qualidade

Foram implementados testes automatizados utilizando Pytest.

O GitHub Actions executa os testes automaticamente a cada push ou pull request, garantindo maior confiabilidade do sistema.

---

## 🔄 Mudança de Escopo

Durante o desenvolvimento, foi adicionada a funcionalidade de exclusão de tarefas.

Essa mudança foi necessária para melhorar a usabilidade e tornar o sistema mais completo dentro do escopo do projeto.

---

## ▶️ Como executar o projeto

```bash
# ativar ambiente virtual
venv\Scripts\activate

# instalar dependências
pip install -r requirements.txt

# executar aplicação
python src/app.py
👨‍💻 Autor

Clayton França
Curso: Análise e Desenvolvimento de Sistemas


---

# 💾 Depois disso você faz:

```bash id="git2"
git add README.md
git commit -m "docs: corrige formatação e estrutura do README"
git push