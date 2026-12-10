FROM mcr.microsoft.com/devcontainers/javascript-node:22

# Habilita o Corepack para o Yarn e pnpm funcionarem nativamente
RUN corepack enable

# Instala o cliente de linha de comando do SQLite
RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
    && apt-get install -y --no-install-recommends sqlite3 \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*
