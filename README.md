# Sistema de Agendamentos (Django)

Aplicação web em Python e Django para gerenciar agendamentos de clientes, com proteção contra conflito de horário: o banco de dados impede dois agendamentos no mesmo dia e horário.

## Funcionalidades

- Cadastro de agendamento com cliente, serviço, data e horário
- Listagem de agendamentos
- Edição e exclusão de agendamentos
- Validação de conflito de dia e horário no banco de dados
- Painel administrativo nativo do Django

## Tecnologias

- Python e Django
- HTML e CSS
- SQLite

## Como rodar

```bash
git clone https://github.com/vitoriasantos03-web/sistema-de-agendamentos-django.git
cd sistema-de-agendamentos-django
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Depois abra http://127.0.0.1:8000 no navegador.
