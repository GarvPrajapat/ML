FROM python:3.15

COPY --from=ghcr.io/astral-sh/uv:0.13.13 /uv /uvx /bin/

ADD . /app

WORKDIR /app

RUN uv sync --locked

EXPOSE 8000

CMD [ "uv","run","uvicorn","/backend/main:app","--host","0.0.0.0","--port","8000" ]