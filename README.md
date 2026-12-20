# FastAPI Products API

A REST API for managing products, built with Python, FastAPI, and PostgreSQL.

The application supports creating, retrieving, updating, deleting, and searching products. It uses a layered architecture to separate API routing, database operations, and data validation.

## Features

- Create new products
- Retrieve all products or a specific product by ID
- Update existing products
- Delete products
- Search products by maximum price
- Validate incoming data using Pydantic
- Store product data in PostgreSQL
- Manage database configuration using environment variables
- Return appropriate HTTP status codes and error responses

## Tech Stack

- **Python** — Backend programming language
- **FastAPI** — REST API framework
- **PostgreSQL** — Relational database
- **Docker** — Containerized PostgreSQL environment
- **Psycopg 3** — PostgreSQL database driver
- **Pydantic** — Request validation and data models
- **Uvicorn** — ASGI web server
- **python-dotenv** — Environment variable management

## Project Structure

```text
fastapi-practice/
├── main.py
├── database.py
├── models.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── routers/
│   └── products.py
└── repositories/
    └── products.py
```

### Architecture

The application separates responsibilities into several components:

- `main.py` — Creates the FastAPI application and registers routers.
- `database.py` — Manages PostgreSQL connections.
- `models.py` — Defines Pydantic models and validation rules.
- `routers/products.py` — Handles HTTP requests and responses.
- `repositories/products.py` — Executes SQL queries and handles database operations.

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/fastapi-products-api.git
cd fastapi-products-api
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start PostgreSQL with Docker

Make sure Docker is installed and running.

Create a PostgreSQL container:

```bash
docker run -d \
  --name fastapi-postgres \
  -e POSTGRES_USER=appuser \
  -e POSTGRES_PASSWORD=devpassword \
  -e POSTGRES_DB=products_db \
  -p 127.0.0.1:5433:5432 \
  -v fastapi_postgres_data:/var/lib/postgresql/data \
  postgres:17
```

For Windows PowerShell, run the command on a single line or replace the line-continuation backslashes with PowerShell backticks.

The database is accessible at `127.0.0.1:5433`.

### 5. Configure Environment Variables

Copy `.env.example` to `.env` and update the configuration if necessary.

Example:

```dotenv
DB_HOST=127.0.0.1
DB_PORT=5433
DB_NAME=products_db
DB_USER=appuser
DB_PASSWORD=devpassword
```

The `.env` file is excluded from version control to prevent accidental exposure of credentials.

The credentials above are intended for local development only.

### 6. Create the Database Table

Connect to PostgreSQL:

```bash
docker exec -it fastapi-postgres psql -U appuser -d products_db
```

Execute:

```sql
CREATE TABLE products (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    price NUMERIC(10, 2) NOT NULL,
    CONSTRAINT products_price_check
        CHECK (price > 0 AND price <= 10000)
);
```

### 7. Run the Application

```bash
python -m uvicorn main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/products` | Retrieve all products |
| GET | `/products/{product_id}` | Retrieve a product by ID |
| POST | `/products` | Create a new product |
| PATCH | `/products/{product_id}` | Update a product |
| DELETE | `/products/{product_id}` | Delete a product |
| GET | `/search?max_price=100` | Find products within a maximum price |

### Create a Product

**POST** `/products`

Request body:

```json
{
  "name": "Keyboard",
  "price": 99.99
}
```

Successful response: `201 Created`

### Update a Product

**PATCH** `/products/1`

Request body:

```json
{
  "price": 79.99
}
```

Only the provided fields are updated.

### Search Products

**GET** `/search?max_price=100`

Returns products with prices less than or equal to the specified value.

## Validation Rules

Product data is validated using Pydantic and PostgreSQL constraints.

| Field | Validation |
|---|---|
| `name` | String containing 3–50 characters |
| `price` | Number greater than 0 and less than or equal to 10,000 |
| `max_price` | Query parameter between 0 and 1,000 |

Invalid request data returns HTTP `422 Unprocessable Entity`.

Requests for nonexistent products return HTTP `404 Not Found`.

## Future Improvements

- Database connection error handling
- Automated API tests
- Docker Compose configuration
- SQLAlchemy integration
- Database migrations with Alembic
- Authentication and authorization
- Pagination and advanced filtering

## Project Status

**In development**

This project is part of a hands-on Python backend development learning portfolio. It focuses on REST API design, PostgreSQL integration, application architecture, and practical backend development.