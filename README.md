# PyNest URL Shortener

Um encurtador de URLs simples construído com **PyNest**. Você envia uma URL longa, recebe um código curto e, ao acessar esse código, é redirecionado para a URL original.

> 📚 **Projeto de estudo.** O objetivo aqui é aprender na prática a arquitetura modular do PyNest (à la NestJS), injeção de dependências, DTOs com Pydantic e persistência local com TinyDB. Não é feito para produção.

## O que ele faz

- **Encurtar:** recebe uma URL original e gera um código curto aleatório (6 caracteres).
- **Listar:** retorna todas as URLs já encurtadas.
- **Redirecionar:** ao acessar o código, redireciona (HTTP 302) para a URL original.

Os dados são gravados em um arquivo JSON local (`src/database/db.json`) via TinyDB, então sobrevivem ao reinício do servidor.

## Tecnologias

| Tech | Para quê |
|------|----------|
| [PyNest](https://github.com/PythonNest/PyNest) | Framework web modular (controllers, modules, DI) sobre FastAPI |
| [FastAPI](https://fastapi.tiangolo.com/) | Roda por baixo do PyNest (rotas, redirect, validação) |
| [Pydantic](https://docs.pydantic.dev/) | Validação e tipagem dos DTOs de entrada/saída |
| [TinyDB](https://tinydb.readthedocs.io/) | Banco NoSQL local em arquivo JSON |
| [nanoid](https://github.com/puyuan/py-nanoid) | Geração dos códigos curtos aleatórios |
| [uv](https://docs.astral.sh/uv/) | Gerenciador de dependências e execução |
| [Ruff](https://docs.astral.sh/ruff/) | Linter/formatter |

Requer **Python 3.12+**.

## Estrutura de pastas

```
src/
├── app_module.py                # Módulo raiz: junta os módulos e cria o app
├── common/
│   └── utils.py                 # UtilsService — gera os códigos curtos (nanoid)
├── database/
│   ├── database_module.py
│   ├── database_service.py      # TinyDBService — expõe o TinyDB e o Query
│   └── db.json                  # Arquivo de dados (gerado/atualizado em runtime)
├── health/                      # Módulo de health check
│   ├── health_controller.py
│   ├── health_module.py
│   └── health_service.py
└── url_shortener/               # Módulo principal do encurtador
    ├── url_shortener_controller.py   # Rotas HTTP (/short)
    ├── url_shortener_module.py       # Fiação: controller + providers
    ├── url_shortener_service.py      # Regra de negócio
    └── dtos/
        ├── create_short_url_input_dto.py    # Entrada do POST
        ├── create_short_url_output_dto.py   # Saída do POST
        └── list_short_urls_output_dto.py    # Saída do GET de listagem
```

A ideia é o padrão modular do PyNest: cada **módulo** declara seus `controllers` e `providers`, e as dependências (services) são **injetadas via construtor** — não se instancia nada na mão.

## Como rodar

Pré-requisito: [uv](https://docs.astral.sh/uv/) instalado.

```bash
# instalar as dependências
uv sync

# subir o servidor (porta 8000, com reload)
uv run python main.py
```

A API sobe em `http://localhost:8000`.

## 📖 Documentação

A API é **totalmente documentada** via OpenAPI 3.1 — cada endpoint tem título, descrição,
modelos de entrada/saída, status codes e exemplos, com as rotas agrupadas por tags
(`URL Shortener` e `Health`). A documentação é gerada automaticamente e fica disponível em:

- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`
- **Schema OpenAPI (JSON):** `http://localhost:8000/openapi.json`

## Endpoints e exemplos

Todas as rotas do encurtador ficam sob o prefixo `/short`.

### Criar uma URL curta

```bash
curl -X POST http://localhost:8000/short/ \
  -H "Content-Type: application/json" \
  -d '{"original_url": "https://exemplo.com/uma-pagina-bem-longa"}'
```

Resposta:

```json
{
  "original_url": "https://exemplo.com/uma-pagina-bem-longa",
  "short_url": "http://localhost:8000/short/a1b2c3"
}
```

### Listar todas as URLs

```bash
curl http://localhost:8000/short/
```

Resposta:

```json
{
  "urls": [
    {
      "original_url": "https://exemplo.com/uma-pagina-bem-longa",
      "short_url": "http://localhost:8000/short/a1b2c3"
    }
  ]
}
```

### Redirecionar pelo código

```bash
# -L segue o redirect até a URL original
curl -L http://localhost:8000/short/a1b2c3
```

Retorna **302 Found** com o header `Location` apontando para a URL original.
Se o código não existir, retorna **404 Not Found**.
