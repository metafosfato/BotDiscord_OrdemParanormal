# Bot Discord — IA e busca vetorial

[![Testes Python](https://github.com/metafosfato/BotDiscord_OrdemParanormal/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/metafosfato/BotDiscord_OrdemParanormal/actions/workflows/tests.yml)

Projeto pessoal de um assistente de sessões de RPG no Discord, com regras de domínio implementadas em Python e recuperação de contexto por busca vetorial. O projeto é independente e utiliza serviços externos configurados pelo usuário.

## Funcionalidades

- Importação de uma ficha pública a partir do C.R.I.S., com extração de dados e fallback de demonstração.
- Execução de testes de perícia pelo domínio da aplicação.
- Interação narrativa com a API Gemini, memória de sessão e recuperação de contexto (RAG).
- Geração de embeddings e armazenamento de vetores no PostgreSQL/Supabase com pgvector.
- Interface de comandos do Discord e adaptador opcional de síntese de voz.

## Arquitetura

```mermaid
flowchart LR
    Discord[Discord / comandos] --> Casos[Casos de uso]
    Casos --> Dominio[Entidades e regras]
    Casos --> Portas[Interfaces de serviço]
    Portas --> LLM[Gemini]
    Portas --> RAG[Supabase / pgvector]
    Portas --> CRIS[Importação HTTP]
    Portas --> Memoria[Repositório em memória]
```

| Pasta | Responsabilidade |
| --- | --- |
| [`src/domain`](src/domain) | Entidades, regras e contratos |
| [`src/use_cases`](src/use_cases) | Fluxos da aplicação |
| [`src/adapters`](src/adapters) | Integrações com serviços externos |
| [`src/infrastructure`](src/infrastructure) | Cliente Discord e configuração de banco |
| [`scripts`](scripts) | Esquema vetorial e ingestão de dados |
| [`tests`](tests) | Testes automatizados com serviços simulados |

## Executar localmente

Pré-requisitos: Python 3.10 ou superior e Git.

```bash
git clone https://github.com/metafosfato/BotDiscord_OrdemParanormal.git
cd BotDiscord_OrdemParanormal
python -m venv .venv
```

Ative o ambiente virtual (`.venv\Scripts\activate` no Windows ou `source .venv/bin/activate` no Linux/macOS) e instale as dependências:

```bash
python -m pip install -r requirements.txt
python -m pytest -q
```

Os testes não precisam de credenciais do Discord, Gemini ou Supabase. Eles cobrem regras de domínio, fallback de RAG, importação de fichas e orquestração de casos de uso com respostas controladas.

Para executar o bot, copie `.env.example` para `.env` e preencha `DISCORD_TOKEN`, `GEMINI_API_KEY` e, para busca vetorial, `SUPABASE_URL` e `SUPABASE_KEY`. Configure as permissões do seu aplicativo Discord e prepare um projeto de banco próprio usando [`scripts/schema.sql`](scripts/schema.sql). Em seguida execute `python main.py`.

Use somente documentos e dados que você tem autorização para indexar. O script de ingestão é opcional e requer credenciais de um ambiente de teste.

## Evidências de desenvolvimento

- [Implementação da arquitetura em camadas](https://github.com/metafosfato/BotDiscord_OrdemParanormal/commit/7cedfb1).
- [Implementação de RAG e embeddings com pgvector](https://github.com/metafosfato/BotDiscord_OrdemParanormal/commit/8a85863).
- [Suite de testes](tests).

## Estado do projeto

Protótipo voltado ao estudo de integração de IA, arquitetura de software e testes. A execução com serviços reais depende de configuração e disponibilidade externas. A transcrição de áudio ainda é um ponto de extensão.
