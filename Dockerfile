FROM python:3.14-slim

WORKDIR /app
RUN pip install --no-cache-dir uv==0.14.0

COPY pyproject.toml uv.lock README.md ./
COPY src ./src
RUN uv sync --locked --no-dev

COPY server.py web.py ./
RUN useradd --create-home app && chown -R app /app
USER app

ENV HOST=0.0.0.0 PORT=8000
EXPOSE 8000
CMD [".venv/bin/python", "web.py"]
