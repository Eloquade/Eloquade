<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
    <img src="assets/header-light.svg" width="100%" alt="Lawrence Perez — Odoo developer, AI automation and DevOps. Odoo 17 to 19, n8n, RAG, Docker. Based in Manila.">
  </picture>
</h1>

I build Odoo modules that talk to the outside world — phone calls, SMS, LLMs
and n8n flows — and I deploy and run them myself on Docker and Proxmox.
Solution Specialist (Odoo / DevOps) at Golden Suntec Solutions, open to remote
Odoo, DevOps and AI-automation work.

## Selected work

### AI supplier caller for Odoo 19

**Problem:** buyers lose hours phoning suppliers to chase RFQ prices and lead
times.

**What I built:** two Odoo 19 modules. `purchase_voice_agent` phones suppliers
with an AI voice agent and writes the transcript and extracted quote back to
the RFQ. `purchase_texting_agent` sends RFQs by SMS and turns supplier replies
into RFQ alternatives. n8n workflows dispatch due calls and notify the buyer.

**Stack:** Odoo 19 · Python · Asterisk 22 · Pipecat · any OpenAI-compatible
LLM · Piper TTS · n8n

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/flow-ai-caller-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/flow-ai-caller-light.svg">
  <img src="assets/flow-ai-caller-light.svg" width="560" alt="Flow: 1, buyer queues RFQ calls in Odoo 19. 2, n8n dispatches the calls that are due. 3, voice agent asks price, lead time and stock. 4, transcript and quote land on the RFQ.">
</picture>

Source: private repo `odoo_ai_caller`. Walkthrough or code review on request.

### Local-first RAG learning platform

**Problem:** company know-how sits in documents and videos nobody has time to
read.

**What I built:** a LAN-hosted platform where staff upload files, an LLM
summarises them into courses and quizzes, and a RAG chat answers questions from
that content. Runs fully local by default; Gemini is an optional fallback.

**Stack:** FastAPI · PostgreSQL + pgvector · Ollama · Whisper · Docker Compose

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/flow-rag-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/flow-rag-light.svg">
  <img src="assets/flow-rag-light.svg" width="560" alt="Flow: 1, staff upload documents and videos. 2, Whisper transcribes and chunks are embedded in pgvector. 3, a local LLM drafts courses and quizzes. 4, RAG chat answers from company content.">
</picture>

Source: private repo `bsb_quick_wins`. Walkthrough or code review on request.

### Dockerized Odoo 19, laptop to production

**Problem:** Odoo environments drift between developer machines, test and
production.

**What I built:** one Dockerfile with two deploy modes — source mounted for
development, fully baked image for production — plus a devcontainer, a compose
file per environment and a OneDev CI buildspec.

**Stack:** Docker · Docker Compose · Odoo 19 · PostgreSQL · OneDev CI

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/flow-odoo-docker-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/flow-odoo-docker-light.svg">
  <img src="assets/flow-odoo-docker-light.svg" width="560" alt="Flow: 1, one Dockerfile for every environment. 2, dev uses mounted source and a devcontainer. 3, test runs an isolated compose stack. 4, production runs a standalone image built by OneDev CI.">
</picture>

Source: private repo `odoo19`. Walkthrough or code review on request.

## Stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=python%2Cjs%2Cts%2Cvue%2Cphp%2Cfastapi%2Cpostgres%2Cdocker%2Clinux%2Cbash%2Cgit&theme=dark&perline=6">
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=python%2Cjs%2Cts%2Cvue%2Cphp%2Cfastapi%2Cpostgres%2Cdocker%2Clinux%2Cbash%2Cgit&theme=light&perline=6">
  <img src="https://skillicons.dev/icons?i=python%2Cjs%2Cts%2Cvue%2Cphp%2Cfastapi%2Cpostgres%2Cdocker%2Clinux%2Cbash%2Cgit&theme=light&perline=6" alt="Python, JavaScript, TypeScript, Vue, PHP, FastAPI, PostgreSQL, Docker, Linux, Bash, Git">
</picture>

Also: Odoo 17–19 (Community, Enterprise, SaaS) · n8n · pgvector · Ollama ·
Asterisk · Proxmox / LXC · WireGuard

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/stats-light.svg">
  <img src="assets/stats-light.svg" width="560" alt="GitHub activity card: contributions in the last 12 months and top languages, refreshed daily.">
</picture>

## Contact

- Email: [perez.lawrence08@gmail.com](mailto:perez.lawrence08@gmail.com)
- Based in Manila (UTC+8) — available for remote work across APAC, EU and US
  hours
