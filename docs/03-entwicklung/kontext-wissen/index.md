---
layout: default
title: "Kontext & Wissen"
parent: "Entwicklung"
nav_order: 3
has_children: true
has_toc: false
description: "Context Engineering, Tokenizing, Embeddings und RAG für wissensbasierte Agenten"
redirect_from: ["/04-agenten-implementierung/kontext-wissen/"]
---

# Kontext & Wissen
{: .no_toc }

Agenten benötigen die passenden Informationen zum richtigen Zeitpunkt. Der Einstieg führt von der Kontextstrategie über die Dokumentaufbereitung bis zur Auswahl eines Retrieval- oder Caching-Verfahrens.

## Themen

| Thema | Inhalt |
|---|---|
| [Context Engineering]({{ '/03-entwicklung/kontext-wissen/context-engineering.html' | relative_url }}) | Informationsauswahl und Kontextfenster gestalten. |
| [Embeddings]({{ '/03-entwicklung/kontext-wissen/embeddings.html' | relative_url }}) | Semantische Repräsentationen für Retrieval verstehen. |
| [Tokenizing & Chunking]({{ '/03-entwicklung/kontext-wissen/tokenizing-chunking.html' | relative_url }}) | Dokumente für Verarbeitung und Abruf aufteilen. |
| [RAG-Konzepte]({{ '/03-entwicklung/kontext-wissen/rag-konzepte.html' | relative_url }}) | Externe Quellen gezielt abrufen und Antworten darauf stützen. |
| [Long Context, RAG und CAG]({{ '/03-entwicklung/kontext-wissen/long-context-cag.html' | relative_url }}) | Vollständigen Kontext, Retrieval und Caching vergleichen. |

## Weiterführend

**Im Agent Lab erkunden:** [Kontext & Wissen]({{ '/visualisierungen/agent_patterns_lab/#context' | relative_url }}){:target="_blank" rel="noopener"} bündelt sieben Demos zu Kontextfenster, Kontextauswahl, RAG, Chunking, Embeddings, Reranking und Gesprächsverlauf. Im [RAG Retrieval & Reranking Explorer]({{ '/visualisierungen/rag_retrieval_reranking/' | relative_url }}){:target="_blank" rel="noopener"} kannst du untersuchen, welche Belege in den Modellkontext gelangen.
