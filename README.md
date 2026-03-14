# URL Shortener

A URL Shortener web application built with [Django](https://www.djangoproject.com/) and [Django REST Framework](https://www.django-rest-framework.org/). The project is containerized using Docker and relies on PostgreSQL as the primary database and Redis for caching or asynchronous task queues.

## Prerequisites

- [Docker](https://docs.docker.com/get-docker/) installed on your machine
- [Docker Compose](https://docs.docker.com/compose/install/) installed
- [uv](https://github.com/astral-sh/uv) (optional, for local development outside Docker)

## Tech Stack

- **Backend Framework:** Django, Django REST Framework
- **Database:** PostgreSQL (`psycopg` adapter)
- **Cache/Queue:** Redis
- **Package Manager:** `uv`

## Getting Started

### Running with Docker (Recommended)

The easiest way to get the application up and running is by using Docker Compose. This will spin up the web server, the PostgreSQL database, and the Redis server.

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd URL_shortener/shorthener
   ```

2. **Start the services:**
   ```bash
   docker compose up --build
   ```
   This command builds the Docker image for the web application and starts all defined services (`main_server`, `db`, and `redis`).

3. **Access the application:**
   The Django development server should now be accessible at [http://localhost:8000](http://localhost:8000).

### Stopping the Services

To stop the running containers, press `Ctrl+C` in the terminal where Docker Compose is running, or run the following command in another terminal within the same directory:
```bash
docker compose down
```

### Local Development (Without Docker)

If you prefer to run the application locally without Docker, you can use `uv` to manage your environment:

1. **Install uv** (if not already installed):
   Follow the [official uv installation guide](https://github.com/astral-sh/uv).

2. **Sync dependencies and setup the virtual environment:**
   ```bash
   uv sync
   ```

3. **Activate the virtual environment:**
   ```bash
   source .venv/bin/activate
   ```

4. **Run database migrations:**
   Make sure you have a local instance of PostgreSQL and Redis running. You may need to update your `DATABASES` setting in `myapp/settings.py` relative to your local setup or export the required environment variables.
   ```bash
   uv run python manage.py migrate
   ```

5. **Run the development server:**
   ```bash
   uv run python manage.py runserver
   ```

## Environment Variables

The `docker-compose.yaml` file sets up the following environment variables for the containers:

- **Redis:**
  - `REDIS_URL`: `redis://redis:6379/0`
- **PostgreSQL:**
  - `POSTGRES_USER`: `shorthener_user`
  - `POSTGRES_PASSWORD`: `shorthener_password`
  - `POSTGRES_DB`: `shorthener_db`

*(Note: For a production environment, you should manage your secrets more securely, e.g., using `.env` files and Docker secrets).*

## Project Structure

- `pyproject.toml` / `uv.lock`: Project dependencies managed by `uv`.
- `docker-compose.yaml`: Docker compose configuration for the multi-container application.
- `Dockerfile`: Instructions for building the Django backend image.
- `manage.py`: Django's command-line utility.
- `myapp/`: The main Django project configuration directory.

## License

This project is licensed under the [MIT License](LICENSE).
