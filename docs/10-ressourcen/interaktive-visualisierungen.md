---
layout: default
title: Interaktive Visualisierungen
parent: Ressourcen
nav_order: 3
description: "Interaktive Web-Demos für KI-Agenten-Konzepte: Agenten, Kontext & Memory, RAG & Embeddings, Modellsteuerung, Transformer und Betrieb"
has_toc: true
---

# Interaktive Visualisierungen
{: .no_toc }

> **Interaktive Web-Demos für KI-Agenten-Konzepte – organisiert nach Themengebieten**

---

# Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## 🤖 KI-Agenten & Leitprojekt

Agentenbasierte KI-Systeme, LangGraph und das Kurs-Leitprojekt

| Thema | Beschreibung | Link |
|---|---|---|
| **PMO-Assistent (Leitprojekt)** | Interaktive Demo des PMO-Assistenten (Nordlicht Software GmbH) mit Routing, Belegen und Freigabe | [PMO-Assistent]({{ '/visualisierungen/pmo_assistent/' | relative_url }}){:target="_blank" rel="noopener"} |
| **KI-Agent** | Visualisierung eines LLM-basierten KI-Agenten | [KI-Agenten]({{ '/visualisierungen/ki_agenten/' | relative_url }}){:target="_blank" rel="noopener"} |
| **KI-Agenten-Architektur** | Architektur eines LLM-Agenten mit Tool-Aufrufen und Schritt-für-Schritt-Simulation | [KI-Agenten-Architektur]({{ '/visualisierungen/ki_agent_architektur/' | relative_url }}){:target="_blank" rel="noopener"} |
| **Agent Lab** | Sechs Arbeitsreiter: Agenten-Architekturen, Kontext & Wissen, Loop Engineering, State & Checkpoints, Agent Harness und Evaluation (inkl. Mock-Modus) | [Lab öffnen]({{ '/visualisierungen/agent_patterns_lab/' | relative_url }}){:target="_blank" rel="noopener"} · [Zuordnung und Vertiefungen]({{ '/visualisierungen/agent_patterns_lab/#docs' | relative_url }}){:target="_blank" rel="noopener"} |
| **LangGraph** | Interaktiver Explainer zu LangGraph-Konzepten (State, Nodes, Edges, Routing) | [Interaktiver Explainer]({{ '/visualisierungen/langgraph_explainer/' | relative_url }}){:target="_blank" rel="noopener"} |

---

## 🧠 Kontext, Memory & Tokens

Kontextfenster, Memory-Strategien, Tokenisierung und Token-Kosten

| Thema | Beschreibung | Link |
|---|---|---|
| **Context Engineering** | Kontextfenster eines Agenten und vier Kontextfehler (Poisoning, Distraction, Confusion, Clash) mit passender Gegenmaßnahme | [Context Engineering]({{ '/visualisierungen/context_engineering/' | relative_url }}){:target="_blank" rel="noopener"} |
| **Trimming und Summary** | Context-Management-Strategien (Trimming, Summary) für LangGraph Memory | [Trimming und Summary]({{ '/visualisierungen/trimming_summary/' | relative_url }}){:target="_blank" rel="noopener"} |
| **Kontextfenster** | Demo zum Kontext-Verlust bei begrenzter Kontextkapazität | [Kontextfenster]({{ '/visualisierungen/kontextfenster/' | relative_url }}){:target="_blank" rel="noopener"} |
| **Token-Verbrauch & Caching** | Token-Kosten und Prompt Caching visualisiert | [Token-Verbrauch & Caching]({{ '/visualisierungen/token_verbrauch_caching/' | relative_url }}){:target="_blank" rel="noopener"} |
| **Tokenizer** | OpenAI Tokenizer – Token-Visualisierung *(extern)* | [OpenAI Tokenizer](https://platform.openai.com/tokenizer) |
| **Tokenizer Playground** | Token-Visualisierung mit Kontextfenster *(extern)* | [GPT Tokenizer Playground](https://gpt-tokenizer.dev/) |

---

## 📚 RAG & Embeddings

Retrieval Augmented Generation, Vektorräume und semantische Suche

| Thema | Beschreibung | Link |
|---|---|---|
| **RAG-Pipeline** | Visualisierung der RAG-Architektur (Indexierung & Inferenz) | [RAG-Pipeline]({{ '/visualisierungen/rag_prozess_visualisierung/' | relative_url }}){:target="_blank" rel="noopener"} |
| **RAG Chunking Explorer** | Chunking-Strategien für RAG im Vergleich (Recursive, Markdown, Token) | [RAG Chunking Explorer]({{ '/visualisierungen/rag_chunking_explorer/' | relative_url }}){:target="_blank" rel="noopener"} |
| **Retrieval & Reranking** | Vektorsuche, BM25 und hybride Suche vergleichen sowie Einfluss von Reranking und MMR auf Precision@K und Recall@K testen | [RAG Retrieval & Reranking Explorer]({{ '/visualisierungen/rag_retrieval_reranking/' | relative_url }}){:target="_blank" rel="noopener"} |
| **Embeddings 2D** | Fahrzeug-Beispiel für Vektorräume, Kosinus-Ähnlichkeit und L2²-Distanz (2D) | [Embeddings 2D]({{ '/visualisierungen/embedding_visual_2d/' | relative_url }}){:target="_blank" rel="noopener"} |
| **Embeddings 3D** | Fahrzeug-Beispiel für Vektorräume, Kosinus-Ähnlichkeit und L2²-Distanz (3D) | [Embeddings 3D]({{ '/visualisierungen/embedding_visual_3d/' | relative_url }}){:target="_blank" rel="noopener"} |
| **Embedding Projector** | TensorFlow Embedding-Visualisierung mit PCA, t-SNE und UMAP *(extern)* | [TF Projector](https://projector.tensorflow.org/?hl=de) |

---

## ⚙️ Modellauswahl, Steuerung & Anpassung

Entscheidungshilfen, Parametrierung, Optimierung und Training von Sprachmodellen

| Thema | Beschreibung | Link |
|---|---|---|
| **Modellauswahl** | Interaktive Entscheidungshilfe für die passende Modellwahl (LLM-Finder) | [Modellauswahl]({{ '/visualisierungen/llm_selector/' | relative_url }}){:target="_blank" rel="noopener"} |
| **Entscheidungshilfe Modellsteuerung** | Decision Matrix für 15 bewährte Modellsteuerungs-Ansätze | [Modellsteuerung]({{ '/visualisierungen/modellsteuerung/' | relative_url }}){:target="_blank" rel="noopener"} |
| **LLM-Parameter** | Bedeutung und Einstellung von Sampling-Parametern (Temperature, Top-p, Top-k) | [LLM-Parameter]({{ '/visualisierungen/llm_parameter/' | relative_url }}){:target="_blank" rel="noopener"} |
| **DSPy** | Programmier- und Optimierungsmodell für LM-Pipelines (optionale Vertiefung) | [DSPy]({{ '/visualisierungen/prompt_dspy/' | relative_url }}){:target="_blank" rel="noopener"} |
| **Quantisierung LLM** | Quantisierung von Sprachmodellen – Bit-Formate, VRAM & Qualitäts-Trade-off | [Quantisierung LLM]({{ '/visualisierungen/quantisierung_llm/' | relative_url }}){:target="_blank" rel="noopener"} |
| **LLM-Training** | Pre-Training, SFT, RL und Evaluation im Überblick | [LLM-Training]({{ '/visualisierungen/llm_training/' | relative_url }}){:target="_blank" rel="noopener"} |
| **LoRA – Fachliche Weiterbildung** | Einsteiger-Visualisierung zu LoRA: Weiterbildungs-Analogie, Agenten-Adapter-Switcher, Parameter & Full FT vs. LoRA vs. QLoRA | [LoRA Weiterbildung]({{ '/visualisierungen/lora_weiterbildung/' | relative_url }}){:target="_blank" rel="noopener"} |

---

## 🔬 Transformer & LLM-Grundlagen

Transformer-Architektur, Skalierung und Inferenz-Ablauf

| Thema | Beschreibung | Link |
|---|---|---|
| **Transformer** | Interaktive Visualisierung der Transformer-Architektur | [Transformer]({{ '/visualisierungen/transformer/' | relative_url }}){:target="_blank" rel="noopener"} |
| **Transformer Explainer** | GPT-2 Transformer interaktiv erklärt – Georgia Tech *(extern)* | [Transformer Explainer](https://poloclub.github.io/transformer-explainer/) |
| **Mixture of Experts** | MoE-Architektur für effiziente LLM-Skalierung | [Mixture of Experts]({{ '/visualisierungen/moe_demo/' | relative_url }}){:target="_blank" rel="noopener"} |
| **LLM-Inferenz** | Tokenisierung, Continuous Batching, Prefill & KV-Cache, Decode-Loop sowie TTFT/ITL-Latenz interaktiv erklärt | [LLM-Inferenz]({{ '/visualisierungen/llm_inferenz/' | relative_url }}){:target="_blank" rel="noopener"} |

---

## 🏭 Prozesse, Automatisierung & Betrieb

Entscheidungshilfen für Prozesse, Delegation und reproduzierbares Deployment

| Thema | Beschreibung | Link |
|---|---|---|
| **Checkliste Automatisierung** | Schritt-für-Schritt-Bewertung eines Automatisierungsprojekts | [Checkliste Automatisierung]({{ '/visualisierungen/checkliste_automatisierung/' | relative_url }}){:target="_blank" rel="noopener"} |
| **KI-Delegation-Poker** | Entscheidungshilfe für die Delegation von Aufgaben an KI *(extern)* | [KI-Delegation-Poker](https://ki-delegation-poker.ralf42-2025.chatgpt.site/teilnehmen) |
| **KI-Prozessoptimierung** | Strukturiertes Framework von der Ideenfindung zur KI-Implementierung | [KI-Prozessoptimierung]({{ '/visualisierungen/ki_prozessoptimierung/' | relative_url }}){:target="_blank" rel="noopener"} |
| **Docker** | Containerisierung einer Anwendung für reproduzierbares Deployment visualisiert | [Docker]({{ '/visualisierungen/docker/' | relative_url }}){:target="_blank" rel="noopener"} |

---

## 🌐 Externe Bildungsressourcen

Weitere interaktive Visualisierungen und Medien von externen Anbietern

| Thema | Beschreibung | Link |
|---|---|---|
| **Imaginary** | Interaktive Mathematik-Programme und Visualisierungen *(extern)* | [Imaginary](https://www.imaginary.org/de/programs) |
| **DeepDive Audios GenAI** | Audio-Ressourcen zu Generativer KI *(extern)* | [DeepDive Audios GenAI](https://open.spotify.com/show/4nxwhKtK2tvNeDoHS91iY9?si=qLmrGhxmStu6NpZD6_DLZg&nd=1&dlsi=b1bfd4c659384aad) |

---

## Abgrenzung zu verwandten Dokumenten

| Dokument | Frage |
|---|---|
| [Entwicklung]({{ '/03-entwicklung/' | relative_url }}){:target="_blank" rel="noopener"} | Welche fachlichen Bausteine erklären die Visualisierungen? |
| [Qualität & Sicherheit]({{ '/05-qualitaet-sicherheit/' | relative_url }}){:target="_blank" rel="noopener"} | Wie werden die gezeigten Abläufe bewertet und abgesichert? |

---

**Version:** 1.4<br>
**Stand:** Dezember 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.
