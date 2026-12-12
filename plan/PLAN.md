# AgentDesk v2 – Build Plan

**Goal:** a customer-support AI for **Lanka Threads**, an online clothing shop. It answers in English and Singlish
from the shop's docs, checks orders and stock in a database, and hands off to a human when it isn't sure.

**Why:** to learn how RAG and AI agents really work, and to build a CV project with **measured results**.

**Tech stack:** Python 3.12 · Gemini (chat + embeddings) · ChromaDB · SQLite · FastAPI · Docker.
No LangChain for sprints 1–4 (we build it from scratch to learn). Decide on LangGraph in sprint 5.

## How we work

1. Explain the idea in plain words.
2. Write a small piece of code (usually 10–40 lines).
3. Run it and see it work.
4. Commit with a clear message.
5. Only move on after saying **"next"**.

One sprint is about 1 week of part-time work (5–8 hours).

## Summary

| Sprint | Theme | Milestone | Status |
|---|---|---|---|
| 1 | Setup + chat | | ⬜ |
| 2 | Basic RAG | 🎉 Working bot | ⬜ |
| 3 | Evaluation | | ⬜ |
| 4 | Improve Singlish | 🎉 Measured results | ⬜ |
| 5 | Database + tools | 🎉 Real agent | ⬜ |
| 6 | Hand-off + safety | | ⬜ |
| 7 | API + web UI | | ⬜ |
| 8 | Deploy + polish | 🎉 CV-ready | ⬜ |

---

## Sprint 0 – Knowledge base ✅
- [x] Write the Lanka Threads docs: products, size guide, delivery, returns, FAQ

## Sprint 1 – "Hello, bot" (setup + basic chat)
**Goal:** get Python and Gemini working, and chat with the AI in the terminal.
- [ ] Set up the venv, install packages, set up `.env`
- [ ] Test a Gemini call ("hello")
- [ ] Build a chat loop: you type, Gemini replies
- [ ] Commit the docs and the chat loop

**Demo:** a terminal chat with Gemini (it doesn't know the shop yet).
**Learn:** how an LLM API works, keeping API keys safe.

## Sprint 2 – "It knows the shop" (basic RAG)
**Goal:** the bot answers using Lanka Threads' docs.
- [ ] Load the docs and split them into chunks (print them to see)
- [ ] Turn the chunks into embeddings
- [ ] Search: question → top 3 chunks, with scores
- [ ] Send the chunks to Gemini → answer with citations, or "I don't know"

**Demo:** "Kandy walata delivery kiyada?" → "Rs. 450, 2–3 days [delivery_policy.md]"
**Learn:** chunking, embeddings, cosine similarity, grounding.
**Milestone 1 🎉:** a working RAG bot.

## Sprint 3 – "Prove it works" (evaluation)
**Goal:** measure how good the bot really is.
- [ ] Write 30 test questions (15 English, 15 Singlish) with expected answers
- [ ] Script 1: did retrieval find the right doc? (hit rate)
- [ ] Script 2: is the answer correct? Did it make anything up? (LLM-as-judge)
- [ ] Record the first results in the README

**Demo:** a results table, for example "English 90%, Singlish 65%".
**Learn:** how AI systems are evaluated.

## Sprint 4 – "Make Singlish better" (improve + save)
**Goal:** fix the weak spots and prove it with numbers.
- [ ] Store vectors in ChromaDB (fast start-up, no re-embedding)
- [ ] Rewrite Singlish questions into English before searching
- [ ] Run the evals again and compare before and after

**Demo:** "Singlish accuracy: 65% → 85%".
**Learn:** vector databases, query rewriting, data-driven improvement.
**Milestone 2 🎉:** a measured, improved RAG system.

## Sprint 5 – "It can check orders" (database + tools)
**Goal:** the bot looks up real data, not just docs.
- [ ] Design an SQLite database: products, stock, orders (plus fake orders)
- [ ] Tools: `check_stock(product, size)`, `get_order_status(order_id)`
- [ ] Gemini function calling: the AI decides when to use a tool
- [ ] Decide whether to try LangGraph

**Demo:** "LT-20451 order eka koheda?" → "Dispatched, arriving tomorrow."
**Learn:** database design, function calling, agents.
**Milestone 3 🎉:** a real AI agent.

## Sprint 6 – "Safe and smart" (hand-off + guardrails)
**Goal:** know when to stop and pass the conversation to a human.
- [ ] Detect low confidence or angry customers → create a ticket with a summary
- [ ] Block prompt-injection attempts ("ignore your rules…")
- [ ] Mask phone numbers and other personal data in logs
- [ ] Add eval cases for the hand-off and the blocking

**Demo:** an angry customer gets "I've passed this to our team" and a ticket is created.
**Learn:** AI safety, escalation design.

## Sprint 7 – "On the web" (API + chat UI)
**Goal:** use it from a browser, not only the terminal.
- [ ] FastAPI backend with a `/chat` endpoint
- [ ] A simple web chat page (HTML/JS)
- [ ] Keep conversation history per user

**Demo:** chat with the bot in a browser.
**Learn:** building APIs, connecting frontend and backend.

## Sprint 8 – "Ship it" (deploy + polish)
**Goal:** make it CV-ready, with a live link.
- [ ] Tests and Docker
- [ ] Deploy online (Render, Railway or Google Cloud Run)
- [ ] Final README: architecture diagram, results table, demo GIF, how to run it

**Demo:** a public link for your CV and LinkedIn.
**Milestone 4 🎉:** project complete.
