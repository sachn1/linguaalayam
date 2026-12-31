# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

LinguAalayam is a Malayalam lexical knowledge base and MCP server. It ingests four corpora — Olam (EN→ML), Datuk (ML→ML), Shabdataaravali/Sayahna (ML→ML, classical 1917), and Ekkurup (EN→ML thesaurus) — into a local Postgres + pgvector database and exposes hybrid retrieval (exact headword, fuzzy via mlmorph lemma + edit distance, HNSW semantic) through both a LangGraph RAG pipeline and an MCP server for Claude.

## Local database setup


```bash
docker compose up -d db
docker compose exec db psql -U postgres -d linguaalayam -c "CREATE EXTENSION IF NOT EXISTS vector;"
```

Copy `.env.example` to `.env` — DB values must match `docker-compose.yml` (`DB_HOST=db` from inside containers, `localhost` from the host/your own machine). `POSTGRES_DB` creates the `linguaalayam` database automatically on a fresh volume; the `vector` extension still needs to be enabled explicitly before running migrations or ingest.


## GPU setup (local only)

Use `make install-local` for local development. It runs `poetry install` then auto-detects a GPU via `nvidia-smi` and installs CUDA torch if present. CI uses `poetry install` directly (CPU torch from lockfile).

**IMPORTANT for Claude Code**: After any `poetry lock` or change to `pyproject.toml` on this machine, run `make install-local` — not bare `poetry install` — to preserve the GPU torch override.

CI and Docker builds always use CPU torch — do not change `pyproject.toml` for this.

## Commands

```bash
# Setup
make install-local          # local dev (GPU auto-detected)
poetry install              # CI / CPU-only
poetry run pre-commit install
poetry run alembic upgrade head

# Ingest corpora
poetry run ingest                               # Full ingest (all corpora)
poetry run ingest corpus=debug                  # 50-entry test ingest, small batches
poetry run ingest embedding=multilingual_e5_large

# Test retrieval interactively
poetry run debug-retriever                      # Default query: "run"
poetry run debug-retriever --query "ഓടുക" --top-k 3 --source olam_enml

# RAG pipeline
poetry run rag 'rag.query=run'
RAG_QUERY='what does ephemeral mean?' poetry run rag
poetry run rag 'rag.query=run' llm=openai
poetry run rag 'rag.query=run' llm=nollm       # no API key needed

# Tests
poetry run pytest                               # All tests
poetry run pytest tests/corpus                  # Corpus parser tests only
poetry run pytest tests/database                # DB tests (SQLite in-memory, no Postgres needed)

# Lint / format
poetry run ruff check .
poetry run ruff format .

# Database dump / restore (DVC-tracked, see scripts/db_dump.sh and scripts/db_restore.sh)
scripts/db_dump.sh                              # dump live db, push to DVC remote
scripts/db_restore.sh                           # pull dump from DVC, restore into running db
dvc pull && scripts/db_restore.sh               # skip `poetry run ingest`, use a pre-built db instead

# One-off maintenance
poetry run backfill-geoip +dry_run=true         # preview resolving city/region on old request_log rows
poetry run backfill-geoip                       # write it
```

## GCP deployment (production)

The app runs on **Cloud Run**; Postgres stays on the Hetzner VPS (reached via Direct VPC egress + Cloud NAT — see
`terraform/RUNBOOK.md` for the full infra and its safe-apply policy). A dormant copy of the app on Hetzner is kept
as a manual rollback path only (`.github/workflows/cd.yml`, `workflow_dispatch`-only) — it does not serve traffic.

```bash
# Deploy automation lives in .github/workflows/cd-cloud-run.yml (workflow_dispatch, or
# automatic on every "Bump Version" completion). Manual equivalent, if ever needed:
gcloud builds submit --tag europe-west1-docker.pkg.dev/linguaalayam/linguaalayam/linguaalayam:latest .
gcloud run jobs execute linguaalayam-migrate --region europe-west1 --project linguaalayam --wait
gcloud run deploy linguaalayam --image europe-west1-docker.pkg.dev/linguaalayam/linguaalayam/linguaalayam:latest --region europe-west1 --project linguaalayam
```

**IMPORTANT for Claude Code**: never run a bare `terraform apply` — always go through `terraform/scripts/safe-apply.sh`
(reviews the plan, hard-stops on any destroy/replace). See `terraform/RUNBOOK.md`.

## Architecture

See [docs/architecture.md](docs/architecture.md) for full diagrams and module reference.

**Ingestion flow:**

```
TSV corpus files
  → corpus parsers (linguaalayam/corpus/)
  → EmbeddingService (linguaalayam/embeddings/)   # sentence-transformers → Vector(768)
  → VectorCheckpoint (linguaalayam/scripts/)       # JSONL fault-tolerance
  → batch_insert() (linguaalayam/database/)        # Postgres ON CONFLICT DO NOTHING
```

**RAG query flow** (the CLI pipeline, `rag/pipeline.py` — used by `poetry run rag`, MCP, REST, and eval):

```
user query
  → understand_query (regex → LLMAdapter fallback)
  → DictionaryTools (exact / fuzzy / semantic)
  → CrossEncoderReranker (optional)
  → LLMAdapter.complete() or formatted candidates (nollm)
```

The web UI's `/search` route (`api/web/routes.py`) does *not* follow this same graph — it calls `DictionaryTools`
directly with its own, more elaborate flow (no `semantic_lookup`, always fuzzy-first, plus Manglish/Varnam
fallback and phrase decomposition for AI Answer). See `docs/architecture.md`'s "REST API and web UI" section
for the real web-path flow.

**MCP server:** tools (exact/fuzzy/semantic) + resource `dictionary://{headword}` → DictionaryTools → Postgres

### Key modules

| Module | Purpose |
|---|---|
| `linguaalayam/models/entries.py` | Entry types (`OlamEntry`, `DatukEntry`, `SayahnaEntry`, `EkkurupEntry`), each with `to_embed_text()` |
| `linguaalayam/models/orm.py` | SQLAlchemy `DictionaryEntry` ORM — headword, embed_text, JSONB data, Vector(768) — and the `HeadwordLookup` side table (clean headword per entry) |
| `linguaalayam/corpus/base.py` | `parse_definition_tsv()` — shared 3-column TSV helper used by `enml.py` and `datuk.py` |
| `linguaalayam/corpus/` | One parser per corpus (`enml.py`, `datuk.py`, `sayahna.py`, `ekkurup.py`), each exposes `parse()` |
| `linguaalayam/embeddings/service.py` | `EmbeddingService` wraps `paraphrase-multilingual-mpnet-base-v2`; exposes `batch_size` and `vector_size` |
| `linguaalayam/database/queries.py` | `batch_insert()`, `similarity_search()` (HNSW cosine), `get_ingested_headwords()` |
| `linguaalayam/database/session.py` | `get_session()` — context-managed DB session helper used across routes and scripts |
| `linguaalayam/llm/adapters/` | `LLMAdapter` ABC + `AnthropicAdapter`, `OpenAIAdapter`, `TogetherAIAdapter` (Qwen 3.5 9B via TogetherAI, server-side default for the web app), `NoLLMAdapter` |
| `linguaalayam/rag/pipeline.py` | LangGraph graph: understand → retrieve → rerank? → synthesize |
| `linguaalayam/rag/query_understanding.py` | `understand_query()` — regex patterns first, LLM fallback for unrecognised phrasings |
| `linguaalayam/rag/reranker.py` | `CrossEncoderReranker` — optional cross-encoder reranking step in the RAG pipeline |
| `linguaalayam/rag/tools.py` | `DictionaryTools` — exact, fuzzy, semantic lookup over a live DB session |
| `linguaalayam/mcp/server.py` | Standalone FastMCP server (stdio) — three tools + `dictionary://{headword}` resource; used by local/CLI clients |
| `linguaalayam/mcp/remote.py` | Production MCP server mounted inside the FastAPI app at `/mcp` — shares `DictionaryTools`/the lazy embedding service with the REST API and web UI; OAuth passthrough, dynamic client registration |
| `linguaalayam/mcp/shared.py` | `format_results()` — shared plain-text formatting used by both MCP server variants |
| `linguaalayam/scripts/ingest.py` | Ingestion entry point with checkpoint-based resumability |
| `linguaalayam/eval/` | Evaluation harness — `eval-retrieval` (CI-wired, retrieval-only metrics: hit@1, hit@k, MRR, tool attribution) plus standalone tooling for preparing eval datasets and comparing embedding models; LLM answer/grounding quality is not covered here |
| `linguaalayam/translation/` | `TranslationService` ABC + `NoOpTranslationService` (default) and `MarianTranslationService` (disabled by default — see TASK-53 on the project board) |
| `linguaalayam/transliteration/` | `core.py` (formal romanisation schemes), `morphology.py` (mlmorph-based analysis), `varnam.py` (informal Manglish via the Varnam API) |
| `linguaalayam/observability/` | Traffic/usage analytics — `RequestLog` ORM model, `RequestLoggingMiddleware` (ASGI, logs only non-bot `/search` requests with a non-empty query — not every request), `log_feature_event()` for non-request analytics events (e.g. Varnam manglish fallback), query helpers (`traffic_by_route_type`, `top_queries`, `top_clients`, `top_outbound_clicks`) |
| `linguaalayam/api/web/` | HTMX web UI package — `routes.py` (the most-changed module, orchestrates `/search`), `llm.py`, `manglish.py`, `decomposition.py` + `synthesis.py` (per-word fallback and citation-grounded AI Answer), `presentation.py`, `confidence.py`, `templates.py`/`prompts.py`; see `docs/architecture.md`'s module table for the per-file breakdown |
| `linguaalayam/api/app.py` | FastAPI app factory — lifespan setup (DB engine, lazy embedding service, translator), mounts the web router, REST `/lookup/*` endpoints, and the MCP server |
| `linguaalayam/api/dependencies.py` | `get_tools()` / `get_translator()` / `get_session_factory()` — shared singletons injected into routes |
| `linguaalayam/api/oauth.py` | `PassthroughOAuthProvider` — OAuth 2.0 authorization server for the Claude.ai browser connector |
| `linguaalayam/api/admin.py` | `/admin/analytics` dashboard (HTMX-polling) + JSON partial, gated by HTTP Basic Auth (`ADMIN_USER`/`ADMIN_PASSWORD`) |
| `linguaalayam/templates/`, `linguaalayam/static/` | Jinja2 templates and static assets served by `api/web/routes.py` — see `docs/architecture.md`'s module table for the per-file breakdown |

### Configuration (Hydra)

Config lives in `config/` with override groups:
- `corpus`: `all` (full ingest) or `debug` (limit=50). Each source entry carries `parser._target_` pointing to its `parse` function — no hardcoded parser map in Python.
- `embedding`: `model` (multilingual-mpnet) or `multilingual_e5_large`
- `llm`: `nollm` (CLI default, no API key needed), `togetherai` (web app's server-side default), `openai`, `anthropic`
- `database`: `local` (default) or `supabase` (adds `sslmode=require`)
- `rag`: query, top_k, source, rerank flag, `reranker_model` (cross-encoder HuggingFace ID)

### Database schema

Table `dictionary_entries`: `source` + `headword` have a UNIQUE constraint (ON CONFLICT DO NOTHING). The `headword_lookup` side table (`entry_id`, `headword_clean`: normalised, lowercase, homograph number stripped; filled at ingest) is what exact and fuzzy matching use, kept apart from the wide vector rows so adding or changing it never rewrites them, so `cat` finds `Cat` and `പുഴ` finds `പുഴ1`. HNSW index on the embedding column (`m=16, ef_construction=64`, cosine distance).

## Project board

Planned work is on the Backlog.md board in `backlog/` (`make project-board`). Read the board before starting, work one task per PR, and keep task PRs (board only) separate from implementation PRs. The full etiquette is in [CONTRIBUTING.md](CONTRIBUTING.md#planning-and-the-project-board).

## Adding a new corpus

1. Create a parser in `linguaalayam/corpus/` exposing a `parse(filepath: Path) -> list[Embeddable]` function.
   - If the format is a 3-column definition TSV (headword, POS, definition), use `parse_definition_tsv` from `corpus/base.py` — one-line body.
   - Otherwise implement parsing directly as in `ekkurup.py` (YAML).
2. Add a source entry to `config/corpus/all.yaml` and `config/corpus/debug.yaml` with `parser._target_` pointing to your `parse` function and `parser._partial_: true`. No Python code change needed in `ingest.py`.

## Adding a new LLM provider

1. Subclass `LLMAdapter` in `linguaalayam/llm/adapters/` — or `LangChainAdapter` if the provider is LangChain-backed (has a chat model with `.invoke()`/`.with_structured_output()`, like Anthropic/OpenAI/TogetherAI all do), which gets you `complete()`/`extract_structured()` for free.
2. Add a YAML config in `config/llm/` with `_target_` pointing to your class.

## Testing notes

Unit tests use an SQLite in-memory database via the `db_cfg` fixture — no running Postgres needed. The `dummy_service` fixture provides a mock `EmbeddingService` with 4-dimensional vectors for fast tests.

**Docstrings**: numpy format throughout. Module, class, private function (leading underscore),
and test function docstrings are always a single line. Only public functions/methods get the
full multi-line numpy format (`Parameters`, `Returns`, `Raises` sections as applicable).

**Prompts**: LLM system prompts live in their own `prompts.py` module next to the code that
uses them (e.g. `linguaalayam/api/web/prompts.py`), not inline among the functions that call
the LLM — keeps a long prompt string from pushing the actual logic down the file.

**Comments vs. tests**: default to no comment. Code should read as self-explanatory from names and structure.
Write a comment only when something genuinely can't be expressed in code — a non-obvious invariant, a workaround
for a specific external bug, a constraint from outside this codebase. Never write a comment to explain *why a
particular input is handled a certain way* ("word X needs special handling because case Y happens") — that's a
test case, not a comment: write a test with that input as the example, and let the test name and assertion carry
the explanation. A comment describing a specific scenario is a sign the scenario should be a test instead.

## Project history

For how a feature or module reached its current shape — prior approaches tried and abandoned, research behind a
threshold or design choice, why something was deliberately *not* built a more obvious way — check `git log` and
the PR it shipped in before asking the owner to repeat context already on record. Several notebooks under
`notebooks/` document real experiments (not disposable scratch) backing specific decisions — e.g. the
fuzzy-matching threshold rewrite and the phrase-decomposition/grounding design — read them before re-deriving
the same investigation from scratch.

## Environment

Requires a `.env` file with: `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`. Set `DB_SSLMODE=require` for hosted Postgres.

Also: `TOGETHER_API_KEY` (required for the web app's server-side AI synthesis default, Qwen 3.5 9B; also used by CLI `llm=togetherai`), `ANTHROPIC_API_KEY`/`OPENAI_API_KEY` (optional, CLI-only — `poetry run rag llm=anthropic`/`llm=openai`; the web app is bring-your-own-key for these providers, never uses a server-side key for them), `MCP_ISSUER_URL` (public URL where `/mcp` is reachable, drives OAuth discovery), `ADMIN_USER`/`ADMIN_PASSWORD` (HTTP Basic Auth for `/admin/analytics`), `GEOIP_DB_PATH` (path to a MaxMind GeoLite2-City `.mmdb`, default `data/geoip/GeoLite2-City.mmdb`, baked into the Docker image — used for `/admin/analytics` location data since Cloud Run has no Cloudflare geo header; missing file degrades gracefully to empty location fields, nothing breaks). See `.env.example` for the full list.

## Versioning

Schema: `major.minor.patch` (semantic versioning, `major_version_zero = true` until v1.0).

Trunk-based flow — all feature and fix branches target `master` directly via PR. The bump workflow runs automatically on every push to `master` and calls `cz bump` which reads conventional commits to determine the increment:

| Commit prefix | Bump |
|---|---|
| `fix:` | patch |
| `feat:` | minor |
| `feat!:` / `BREAKING CHANGE:` footer | major (minor while `major_version_zero = true`) |

To cut v1.0.0: set `major_version_zero = false` in `pyproject.toml`, then include a `feat!:` or `BREAKING CHANGE:` commit in the PR to `master`.

## Embedding models

The sentence-transformer and cross-encoder models download from HuggingFace on first use and cache to `~/.cache/huggingface`. Pre-warm the cache before the first `mcp-server` start:

```bash
python -c "
from sentence_transformers import SentenceTransformer, CrossEncoder
SentenceTransformer('sentence-transformers/paraphrase-multilingual-mpnet-base-v2')
CrossEncoder('cross-encoder/mmarco-mMiniLMv2-L12-H384-v1')
"
```

Models are baked into the linguaalayam-base image layer at build time (see Dockerfile.base) — Docker runs get this for free. The pre-warm step above is only needed for bare-metal/local Python runs outside Docker.
