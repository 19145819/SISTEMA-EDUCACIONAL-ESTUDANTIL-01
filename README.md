# Sistema Acadêmico — Cadastro de Alunos e Cursos (Django)

![Python](https://img.shields.io/badge/Python-3.15%2B-3776AB?style=flat&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.x%20%7C%206.x-092E20?style=flat&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite3-003B57?style=flat&logo=sqlite&logoColor=white)

Aplicação web desenvolvida para a **1ª Experiência de Aprendizagem (1ª EA)** com o tema **Desenvolvimento de aplicações web com Django e Django Admin**. O sistema atende a uma instituição de ensino no gerenciamento de alunos, cursos e matrículas, integrando painel administrativo e páginas web dinâmicas.

---

## Atendimento aos Requisitos da Atividade (Passos 1 a 4)

| Etapa | Requisito Solicitado | Implementação no Projeto |
| :--- | :--- | :--- |
| **Passo 1** | Modelo `Aluno` com `nome`, `sobrenome` e `e-mail` | Definido em `academico/models.py` com validação de e-mail único (`EmailField(unique=True)`). |
| **Passo 2** | Modelo `Curso` (`título`, `descrição`) e matrícula em múltiplos cursos | Definido em `academico/models.py` com relacionamento muitos-para-muitos (`ManyToManyField`) entre `Aluno` e `Curso`. |
| **Passo 3** | `Aluno` no Django Admin + URL, View e Template | Registrado em `academico/admin.py` (`AlunoAdmin`), exibido na rota `/alunos/` via `lista_alunos` e `lista_alunos.html`. |
| **Passo 4** | `Curso` no Django Admin + URL, View e Template | Registrado em `academico/admin.py` (`CursoAdmin`), exibido na rota `/cursos/` via `lista_cursos` e `lista_cursos.html`. |

---

## Estrutura do Projeto

```text
sistema-instituicao-estudantil/
├── core/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py          # Configuração do app 'academico', idioma pt-br e fuso horário
│   ├── urls.py              # Roteamento principal (/admin/ e rotas do app academico)
│   └── wsgi.py
├── academico/
│   ├── migrations/          # Migrações do banco de dados
│   ├── templates/
│   │   └── academico/
│   │       ├── base.html          # Layout base e barra de navegação
│   │       ├── home.html          # Página inicial com resumo quantitativo
│   │       ├── lista_alunos.html  # Exibição de alunos e cursos matriculados
│   │       └── lista_cursos.html  # Exibição de cursos e alunos inscritos
│   ├── __init__.py
│   ├── admin.py             # Customização de AlunoAdmin e CursoAdmin no Django Admin
│   ├── apps.py
│   ├── models.py            # Modelos Curso e Aluno (ManyToManyField)
│   ├── tests.py             # Testes automatizados de modelos, relacionamento e views
│   ├── urls.py              # URLs do aplicativo (/, /alunos/, /cursos/)
│   └── views.py             # Views home, lista_alunos e lista_cursos
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt
```

---

## Rotas e Funcionalidades Disponíveis

- **`/` (Página Inicial):** Apresenta o total de alunos e cursos cadastrados e atalhos de navegação.
- **`/alunos/` (Listagem de Alunos):** Exibe tabela com nome, sobrenome, e-mail e os cursos em que cada aluno está matriculado.
- **`/cursos/` (Listagem de Cursos):** Exibe os cursos disponíveis, suas descrições e os alunos inscritos em cada turma.
- **`/admin/` (Django Admin):** Painel administrativo para cadastro, edição, exclusão, busca e vinculação horizontal (`filter_horizontal`) entre alunos e cursos.

---

## Como Executar Localmente

### 1. Clonar o repositório
```bash
git clone https://github.com/SEU-USUARIO/sistema-instituicao-estudantil.git
cd sistema-instituicao-estudantil
```

### 2. Criar e ativar o ambiente virtual
**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar as dependências
```bash
python -m pip install -r requirements.txt
```

### 4. Aplicar as migrações e rodar os testes automatizados
```bash
python manage.py migrate
python manage.py test
```

### 5. Criar um superusuário e iniciar o servidor
```bash
python manage.py createsuperuser
python manage.py runserver
```

Acesse no navegador:
- **Aplicação Web:** `[http://127.0.0.1:8000/](http://127.0.0.1:8000/)`
- **Django Admin:** `[http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)`

---

## Autor

**Lucas Santos de Melo**  
Curso Superior de Tecnologia em Análise e Desenvolvimento de Sistemas (ADS) — 1ª Experiência de Aprendizagem (Django e Django Admin)
