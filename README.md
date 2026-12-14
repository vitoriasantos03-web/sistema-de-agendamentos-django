# Sistema de Agendamentos (Django)

Aplicação web em Python e Django para gerenciar agendamentos de clientes, com proteção contra conflito de horário: o banco de dados impede dois agendamentos no mesmo dia e horário. As páginas de agendamento são protegidas por login.

## Funcionalidades

- Login e logout com a autenticação nativa do Django (`django.contrib.auth`)
- Páginas de agendamento acessíveis apenas para usuários logados (`login_required`)
- Cadastro de agendamento com cliente, serviço, data e horário
- Listagem de agendamentos
- Edição e exclusão de agendamentos
- Validação de conflito de dia e horário no banco de dados (constraint única em `data` + `horario`)
- Painel administrativo nativo do Django
- Testes automatizados cobrindo CRUD, conflito de horário e autenticação

## Tecnologias

- Python e Django
- HTML e CSS
- SQLite (banco de dados local, arquivo `db.sqlite3`)

## Como rodar

```bash
git clone https://github.com/vitoriasantos03-web/sistema-de-agendamentos-django.git
cd sistema-de-agendamentos-django
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser  # cria o usuário para fazer login
python manage.py runserver
```

Depois abra http://127.0.0.1:8000 no navegador. Você será redirecionado para a tela de login (`/login/`); entre com o usuário criado no `createsuperuser`. Novos usuários também podem ser criados pelo painel administrativo em http://127.0.0.1:8000/admin/ (não há cadastro público).

## Variáveis de ambiente

A configuração sensível vem de variáveis de ambiente (veja `.env.example`):

| Variável | Descrição |
| --- | --- |
| `DJANGO_SECRET_KEY` | Chave secreta do Django. Sem ela, o projeto usa um placeholder óbvio apenas para desenvolvimento local — nunca use esse placeholder em produção. |
| `DJANGO_DEBUG` | `True` (padrão, desenvolvimento) ou `False` (produção). |

Exemplo (Linux/macOS):

```bash
export DJANGO_SECRET_KEY="uma-chave-longa-e-aleatoria"
export DJANGO_DEBUG=False
python manage.py runserver
```

## Testes

```bash
python manage.py test
```

Os testes (`agendamentos/tests.py`) verificam: criação, listagem, edição e exclusão de agendamentos; rejeição de conflito de data/horário (no formulário e direto no banco); redirecionamento para o login quando deslogado; e login/logout funcionando.
