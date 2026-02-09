# AutoFlex – API de Controle de Produção

## Visão geral do projeto

O AutoFlex é um aplicativo de backend desenvolvido para gerenciar produtos, matérias-primas e planejamento de produção em um cenário industrial.
O sistema calcula quais produtos podem ser produzidos com base nas matérias-primas disponíveis, priorizando os produtos de maior valor agregado para maximizar o valor total da produção.

O aplicativo segue uma arquitetura de API REST, separando a lógica de backend de quaisquer preocupações de frontend.

### Tecnologias usadas

- Python 3
- Django
- Django REST Framework
- MySQL
- Virtual Environment (venv)

## Regras de negócio implementadas

Os produtos e as matérias-primas são gerenciados de forma independente.
Cada produto pode ser composto por uma ou mais matérias-primas, com quantidades necessárias definidas.

- O sistema calcula:
    - Quais produtos podem ser produzidos
    - A quantidade máxima de cada produto
    - O valor total da produção
- A prioridade de produção é baseada no preço do produto (maior valor primeiro).
- O estoque de matéria-prima é consumido virtualmente durante o cálculo (sem alterações no banco de dados).

## Modelo de dados

### Entidades

- Product
    - code
    - name
    - price

- RawMaterial
    - code
    - name
    - stock_quantity

- ProductRawMaterial
    - product
    - raw_material
    - quantity_required

Esta associação representa a lista de materiais para cada produto.

## Como executar o Backend (API)
 - Pré-requisitos
    - Python 3.10+
    - pip
    - Virtualenv
    - MySQL 8+

- Crie o banco no MySQL:
    - databaseName: db_inventory

- Configure as credenciais settings.py:
    - Seção DATABASES.

- Crie o ambiente virtual:
    - python -m venv venv
    - venv/bin/activate

- Instale as dependências:
    - pip install -r requirements.txt

- Execute as migrations:
    - python manage.py migrate

- Inicie o servidor:
    - python manage.py runserver