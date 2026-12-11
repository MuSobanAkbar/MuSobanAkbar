<p align="center">
  <img src="./header.svg" width="100%" alt="Soban Akbar" />
</p>

<p align="center">
  AI engineering, built for production · CS at the University of New Brunswick<br />
  <a href="https://www.linkedin.com/in/soban-akbar/">LinkedIn</a> ·
  <a href="mailto:mu.sobanakbar@gmail.com">Email</a> ·
  Fredericton, NB
</p>

<br />

<p align="center">
  <img src="./terminal.svg" width="100%" alt="torque turns mechanic notes into a priced quote, then ignores a prompt injection that tries to change the price" />
</p>

<p align="center"><sub>A real torque session. The model reads the notes; plain Python sets every price.</sub></p>

<br />

I build AI features that hold up in production: tested with evals, guarded by rules written in code, and watched with logs, metrics and traces.

**Now:** building **blister**, which answers questions about Canadian medicines from Health Canada's drug database. The AI can only call fixed, read-only queries. It never writes SQL.

<br />

### Selected work

**[torque](https://github.com/MuSobanAkbar/torque)** · Python, FastAPI, Groq · [live](https://torque-e5pj.onrender.com/)<br />
Mechanic shorthand in, itemised quote out. Prices and safety rules live in code, every $ in the explanation is checked, and an eval gate in CI covers invented prices and prompt injections.

**[ai-film-roulette](https://github.com/MuSobanAkbar/ai-film-roulette)** · React, FastAPI, Postgres · [live](https://decidealready.onrender.com)<br />
A film picker with spoiler-free AI teasers, sign-in and a Watch later list. Token auth, row-level security, Docker, CI/CD.

**[dispatch](https://github.com/MuSobanAkbar/dispatch-first)** · Python, FastAPI, Prometheus<br />
Sorts customer emails and drafts replies, but never auto-replies to complaints. Eval gate in CI, Grafana dashboards, LLM tracing.

<br />

### Activity

<img src="./heatmap.svg" width="100%" alt="Contribution heatmap" />

<br />

### Stack

**Languages** &nbsp; Python · TypeScript · SQL<br />
**Backend & data** &nbsp; FastAPI · PostgreSQL · React<br />
**AI** &nbsp; tool calling · structured outputs · evals · RAG<br />
**Ops** &nbsp; Docker · GitHub Actions · Prometheus · Grafana · Linux

<br />

### How I build

- **AI reads and writes; code handles anything that must be exactly right.** Prices, totals and safety rules never come from a model.
- **Measure before shipping.** Every AI feature gets an eval set, with separate gates for the failures that matter.
- **Plan for failure.** Timeouts, clean errors, and no private data in logs.
- **Write it down.** Design docs, decision records and honest "known limitations" in every README.
