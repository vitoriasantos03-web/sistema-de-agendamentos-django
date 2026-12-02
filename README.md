#### Sistema de Agendamentos (Django)

Aplicação web desenvolvida em Python e Django para gerenciar horários, clientes e agendamentos de forma organizada, evitando conflitos de agenda. 

#### Funcionalidades

* Cadastro e autenticação de usuários.
* Criação, edição e cancelamento de agendamentos.
* Validação de disponibilidade de horários.
* Painel administrativo nativo do Django para gestão completa dos registros.

#### Tecnologias Utilizadas

* **Back-end:** Python, Django
* **Front-end:** HTML5, CSS3
* **Banco de Dados:** SQLite / PostgreSQL

#### Como rodar o projeto localmente

1. Clone o repositório: 

bash

git clone https://github.com/vitoriasantos03-web/sistema-de-agendamentos-django.git

Use o código com cuidado.

Copiar o texto do código para a área de transferência.
2. Acesse a pasta e crie um ambiente virtual: 

bash

cd sistema-de-agendamentos-django
python -m venv venv

Use o código com cuidado.

Copiar o texto do código para a área de transferência.
3. Ative o ambiente virtual e instale as dependências: 

bash

# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt

Use o código com cuidado.

Copiar o texto do código para a área de transferência.
4. Execute as migrações e inicie o servidor: 

bash

python manage.py migrate
python manage.py runserver

Use o código com cuidado.

Copiar o texto do código para a área de transferência.
