FROM python:3.11

ENV PYTHONUNBUFFERED=1

# Disable Poetry venv creation
ENV POETRY_VIRTUALENVS_CREATE=false
ENV POETRY_NO_INTERACTION=1

WORKDIR /app

# Install Poetry
RUN python -m pip install --upgrade pip \
    && pip install poetry

# Copy dependency files
COPY pyproject.toml poetry.lock ./

# Install dependencies
RUN poetry install --no-root

# Copy project code
COPY mysite/ .
COPY entrypoint.sh ./entrypoint.sh
RUN chmod +x ./entrypoint.sh

# Run entrypoint
ENTRYPOINT ["./entrypoint.sh"]

