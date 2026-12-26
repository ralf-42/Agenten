---
layout: default
title: Tokenizing & Chunking
parent: "Kontext & Wissen"
grand_parent: "Entwicklung"
nav_order: 3
description: Tokenisierung und Chunking für RAG, Kontextfenster und Agenten-Wissensspeicher
has_toc: true
redirect_from: ["/04-agenten-implementierung/kontext-wissen/tokenizing-chunking.html"]
---

# Tokenizing & Chunking
{: .no_toc }

> **Text-Preprocessing für LLMs: Tokenization-Strategien und Chunking-Methoden für RAG**

---

## Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Drei Entscheidungen prägen die Textverarbeitung in LLM-Systemen: welcher Tokenizer verwendet wird, wie groß die Chunks sind und nach welcher Logik sie gebildet werden. In RAG- oder Analyseaufgaben hängt davon oft ab, ob relevante Informationen überhaupt wiedergefunden werden.

Bei unpräzisen, unvollständigen oder instabilen Antworten wird oft zuerst das Modell verdächtigt. Die Ursache liegt häufig früher in der Pipeline: Chunks sind zu klein, Grenzen fallen ungünstig oder Überlappungen erzeugen Rauschen.

## Vom Text zu Chunks

<img src="https://raw.githubusercontent.com/ralf-42/Agenten/main/07_image/tokenizing-chunking-prozess.png" alt="Tokenizing & Chunking Prozess" width="700">
<p><font color='black' size="2">
KI-generiertes Bild
</font></p>

Beim **Tokenizing** wird Text in kleinste Einheiten zerlegt, die Token. Ein Token kann ein Wort, ein Teil eines Wortes oder ein Satzzeichen sein. Jedes Token erhält eine Zahl (ID), mit der das Modell arbeitet.

Beim **Chunking** werden die Token zu verarbeitbaren Blöcken gruppiert. Sind zum Beispiel maximal 4096 Token pro Anfrage erlaubt, muss ein längerer Text in mehrere Chunks aufgeteilt werden. Die Chunks werden nacheinander verarbeitet. Damit der Zusammenhang nicht verloren geht, überlappt jeder Chunk mit dem vorherigen, in der Abbildung um ein Token.

<div style="page-break-after: always;"></div>

## Tokenizer-Typen im Vergleich

| Tokenizer | Prinzip | Vorteile | Nachteile | Verwendung |
|---|---|---|---|---|
| **Byte-Pair Encoding (BPE)** | Häufig auftretende Zeichenpaare werden iterativ zusammengefasst | Kompaktes Vokabular, guter Umgang mit seltenen Wörtern | Training erforderlich | GPT-Modelle, viele Transformer |
| **WordPiece** | Ähnlich wie BPE, optimiert auf Wahrscheinlichkeitsmaximierung | Effizient für mehrsprachige Modelle, gute Generalisierung | Komplexere Implementierung | BERT, DistilBERT |
| **SentencePiece** | Behandelt Text als Rohdaten ohne Whitespace-Annahmen | Funktioniert für alle Sprachen (language-agnostic), keine Vorverarbeitung nötig | Etwas langsamer | T5, XLNet |
| **Whitespace-/Symbol-basiert** | Trennung an Leerzeichen und Satzzeichen | Sehr einfach, schnell, gut für Code | Großes Vokabular, Probleme mit zusammengesetzten Wörtern | Einfache Anwendungen, Code-Analyse |

Für lange, unstrukturierte Texte eignen sich SentencePiece und BPE, weil ihre feinen Subworteinheiten die semantische Bedeutung erhalten. WordPiece passt zu Texten, in denen technische und allgemeine Sprache gemischt vorkommen. In kurzen Texten oder Quellcode bewahren Whitespace-/Symbol-basierte oder speziell für Code angepasste Tokenizer die Struktur.

<div style="page-break-after: always;"></div>

## Chunking-Strategien im Detail

| Strategie | Vorgehen | Vorteile | Nachteile | Anwendung |
|---|---|---|---|---|
| **Zeichenbasiert** | Teilt Text nach fester Zeichenanzahl | Einfach | Kann Wörter oder Sätze mitten durchschneiden | Selten empfohlen, nur für sehr einfache Fälle |
| **Rekursiv** | Trennt zunächst an Absatzgrenzen, dann an Sätzen, schließlich an Wörtern | Erhält mehr Struktur als einfaches Zeichen-Chunking | – | Standard für viele Texttypen |
| **Dokumentbasiert** | Nutzt die Struktur des Dokuments, z. B. Markdown-Header oder HTML-Tags | Semantisch sinnvolle Grenzen | – | Strukturierte Dokumente, technische Dokumentation |
| **Semantisch** | Analysiert die semantische Ähnlichkeit zwischen Sätzen | Hält zusammenhängende Inhalte zusammen | Rechenintensiver | Hochwertige RAG-Systeme |
| **Embeddingbasiert** | Nutzt Embeddings, um semantisch ähnliche Abschnitte zu identifizieren | Sehr genaue semantische Gruppierung | Hoher Rechenaufwand | Retrieval-optimierte Systeme |
| **Agentisch** | Ein KI-Agent analysiert Text und entscheidet über Chunk-Grenzen | Adaptiv, kontextabhängig | Komplex, teuer | Hochspezialisierte Anwendungen, Code-Analyse |

Rekursives Chunking hilft auch bei Texten ohne klare sprachliche Grenzen und bei sehr strukturierten, kurzen Dokumenten. Agentisches Chunking berücksichtigt logische und syntaktische Zusammenhänge und eignet sich deshalb besonders für Code und technische Dokumente.

```mermaid
flowchart TD
    START([Text analysieren]) --> Q1{Ist der Text<br>strukturiert?}

    Q1 -->|JA| DOK[Dokumentbasiertes<br>Chunking]
    Q1 -->|NEIN| Q2{"Ist semantische Kohärenz<br>(inhaltlicher Zusammenhang)<br>wichtig?"}

    Q2 -->|NEIN| ZEICHEN[Einfaches<br>Zeichenbasiertes Chunking]
    Q2 -->|JA| Q3{Ist Rechenleistung<br>verfügbar?}

    Q3 -->|JA| EMBED[Embeddingbasiertes oder<br>Semantisches Chunking]
    Q3 -->|NEIN| REKURSIV[Rekursives<br>Zeichen-Chunking]

    START --> Q4{Ist es Code?}
    Q4 -->|JA| AGENT[Agentisches oder<br>AST-basiertes Chunking]

    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;
    class START input;
    class DOK,ZEICHEN,EMBED,REKURSIV,AGENT output;
```

<div style="page-break-after: always;"></div>

## Chunk-Größe und Überlappung

Ein Chunk sollte jeweils eine komplette logische Einheit erfassen. Längere Texte brauchen dafür größere Chunks, bei kurzen Texten reichen kleinere, präzisere Segmente.

| Chunk-Größe | Wirkung | Risiko oder Einsatz |
|---|---|---|
| **Klein (128–256 Tokens)** | Präzises Retrieval, aber höhere Kosten durch mehr Chunks | Risiko: Kontextverlust |
| **Mittel (256–512 Tokens)** | Guter Kompromiss | Standard für die meisten Anwendungen |
| **Groß (512–1024 Tokens)** | Mehr Kontext, weniger Chunks | Risiko: irrelevante Informationen |

Die Überlappung bewahrt Kontext an den Rändern der Chunks. Präzise Fragebeantwortung profitiert von höherer Überlappung, bei Klassifikation genügt eine geringere.

| Überlappung | Geeignet für |
|---|---|
| **Keine (0 %)** | Völlig unabhängige Chunks |
| **Klein (5–10 %)** | Strukturierte Dokumente |
| **Moderat (10–20 %)** | Standard für RAG |
| **Hoch (30–50 %)** | Aufgaben, bei denen Kontext kritisch ist (Q&A) |

Beide Werte beeinflussen auch den Aufwand. Kleinere Chunks reduzieren den Speicherbedarf und beschleunigen die Verarbeitung, was vor allem bei großen Datenmengen zählt. Eine zu hohe Überlappung erzeugt Redundanz und erhöht Rechenaufwand und Kosten.

<div style="page-break-after: always;"></div>

## Auswahl nach Dokumenttyp und Aufgabe

Die folgenden Werte sind Startpunkte. Eine universell richtige Chunk-Größe gibt es selten: Gute Werte hängen stark davon ab, ob Absätze, Abschnitte, Funktionsblöcke oder stark strukturierte Datensätze verarbeitet werden.

### Dokumenttypen

| Dokumenttyp | Tokenizer | Chunk-Größe | Überlappung | Chunking-Strategie | Begründung |
|-------------|-----------|-------------|-------------|-------------------|------------|
| **Lange Texte** | SentencePiece oder BPE | 512–1024 Tokens | 20–30% | Semantisches & embeddingbasiertes Chunking | Diese Tokenizer zerlegen den Text in kleinere, semantisch sinnvolle Einheiten. Größere Chunks helfen, den Kontext beizubehalten und logische Einheiten in dichten Texten zu bewahren. |
| **Mittel-lange Texte** | WordPiece | 256–512 Tokens | 10–20% | Semantisches Chunking | WordPiece verarbeitet gemischte Sprache gut. Semantisches Chunking fasst narrative und strukturierte Abschnitte gut zusammen, ohne den Text zu stark zu fragmentieren. |
| **Kurze Texte** | Whitespace-/Symbol-basierte Tokenizer | 50–200 Tokens | 0–5% | Rekursives Zeichen-Chunking | Kurze, oft stark strukturierte Texte profitieren von kleinen Chunks. Rekursives Zeichen-Chunking kann helfen, bei fehlenden klaren Grenzen die Struktur zu wahren. |
| **Code & Technische Dokumente** | Whitespace- oder benutzerdefinierte symbolbasierte Tokenizer | Ca. 256 Tokens (pro Funktion/Absatz) | Variabel (minimale Überlappung) | Agentisches Chunking | Die strukturelle Integrität ist entscheidend, um die Semantik des Codes zu erhalten. Agentisches Chunking berücksichtigt funktionale Zusammenhänge und stellt die Intaktheit der Blöcke sicher. |

<div style="page-break-after: always;"></div>

### Anwendungsszenarien

| Szenario | Ziel | Empfohlenes Chunking | Strategie | Begründung |
|----------|------|---------------------|-----------|------------|
| **Antworten auf Fragen** | Exakte Extraktion relevanter Passagen | 512 Tokens mit hoher Überlappung (30–50%) | Kombination aus semantischem und embeddingbasiertem Chunking | Hohe Überlappung stellt sicher, dass der Kontext zwischen den Chunks nicht verloren geht. Semantische Grenzen und embeddingbasierte Analysen erfassen relevante Abschnitte präzise. |
| **Zusammenfassungen** | Verdichtung des Inhalts bei Beibehaltung der Kernaussagen | 256 Tokens mit moderater Überlappung (10–20%) | Semantisches Chunking | Semantisches Chunking bewahrt komplette Sinnabschnitte, sodass die Kernaussagen klar extrahiert werden können, ohne den Kontext zu verlieren. |
| **Informationsretrieval (RAG)** | Effiziente Auffindbarkeit relevanter Abschnitte | 256–512 Tokens mit moderater Überlappung (10–20%) | Embeddingbasiertes Chunking | Embeddingbasiertes Chunking gruppiert semantisch verwandte Inhalte. So werden relevante Informationen leichter auffindbar. |
| **Named Entity Recognition (NER)** | Identifikation wichtiger Entitäten | Ca. 256 Tokens an Satzgrenzen, minimale Überlappung (5–15%) | Semantisches Chunking (ggf. kombiniert mit embeddingbasierten Ansätzen) | Durch an Satzgrenzen ausgerichtete Chunks wird vermieden, dass Entitäten aufgespalten werden. Eine embeddingbasierte Analyse kann zusätzlich helfen, zusammengehörige Entitäten zu erfassen. |
| **Textklassifikation** | Zuweisung von Labels zu Dokumenten oder Abschnitten | Ganze Dokumente oder 512 Tokens, wenig bis keine Überlappung | Semantisches Chunking (optional mit reduzierter Granularität, also gröberem Detailgrad) | Gröbere Unterteilungen verhindern Rauschen, während semantische Einheiten erhalten bleiben, die für die Klassifikation relevant sind. |
| **Code-Kommentierung/Erklärung** | Verständnis und Erklärung von Codeabschnitten | Pro Funktion/Modul, Überlappung nur bei Bedarf | Agentisches Chunking | Agentisches Chunking berücksichtigt syntaktische und semantische Aspekte des Codes. So bleiben logische Zusammenhänge, wie Funktionsdefinitionen, erhalten und lassen sich besser erklären. |

> [!NOTE] Mit echten Dokumenten testen<br>
> Vor einer konkreten Implementierung lohnt sich eine kurze Pilotphase mit echten Dokumenten statt mit Beispieltexten. Häufig zeigen schon zwei oder drei Varianten, ob ein Setup eher Kontext erhält oder eher Rauschen produziert. Relevant sind vor allem Abrufgenauigkeit, Antwortqualität und die Frage, ob wichtige Informationen an Chunk-Grenzen verloren gehen.

## Evaluation & Monitoring

### Metriken für Chunking-Qualität

| Metrik | Aussage |
|---|---|
| **Retrieval Precision** | Anteil relevanter Chunks in den Top-K-Ergebnissen |
| **Retrieval Recall** | Anteil gefundener relevanter Chunks |
| **Context Preservation** | Wird wichtiger Kontext über Chunk-Grenzen hinweg erhalten? |
| **Chunk Size Distribution** | Sind die Chunks gleichmäßig groß? |

### A/B Testing

Sinnvoll ist der Vergleich mehrerer Konfigurationen, zum Beispiel 256 gegen 512 Tokens Chunk-Größe, 10 % gegen 20 % Überlappung oder rekursives gegen semantisches Chunking. Gemessen werden Antwortqualität (manuell oder mit LLM-as-Judge), Retrieval-Geschwindigkeit und Kosten (API-Calls, Compute).

### Tools zum Vergleichen von Chunking-Strategien

Interaktive Demos: [RAG Chunking Explorer]({{ '/visualisierungen/rag_chunking_explorer/' | relative_url }}){:target="_blank" rel="noopener"} (Vergleich verschiedener Chunking-Strategien und Parameter) sowie [LLM-Inferenz (Tokenisierung & Pipeline)]({{ '/visualisierungen/llm_inferenz/' | relative_url }}){:target="_blank" rel="noopener"} (Subword-Tokenisierung in Token-IDs und Weiterverarbeitung in der Inferenz-Pipeline).

- [Chunkwise](https://chunkwise.github.io/) visualisiert Dokument-Chunks und vergleicht mehrere Workflows anhand von Chunk-Metriken und Retrieval-Evaluation. Für eigene Dokumente ist ein Ground-Truth-Datensatz hilfreich. Das Projekt ist Open Source und selbstverwaltet; die dokumentierte Bereitstellung richtet eine AWS-Infrastruktur ein. Auf der Projektseite gibt es einen Walkthrough, aber keine frei nutzbare, gehostete interaktive Demo.
- [Open RAG Eval](https://github.com/vectara/open-rag-eval) ist ein Open-Source-Python-Toolkit zur Evaluation von RAG-Pipelines. Es unterstützt unter anderem LangChain- und LlamaIndex-Connectoren und kann mehrere Chunk-Größen und Überlappungen vergleichen. Es läuft als lokale Evaluation; für die Standardmetriken werden je nach Konfiguration API-Zugangsdaten oder zusätzliche Modelle benötigt.

Wer zunächst nur Chunk-Grenzen an Beispieldokumenten ansehen möchte, kann den [RAG Chunking Simulator](https://a2z.tools/rag-chunking-simulator) direkt im Browser verwenden. Er zeigt einfache Strategien wie rekursives, satz- und absatzbasiertes Chunking, bewertet aber nicht die Retrieval-Qualität. Für einen belastbaren Vergleich müssen repräsentative Fragen und relevante Zielpassagen in eine Evaluation einfließen.

Eine Übersicht weiterer kostenloser Browser-Tools für KI-Anwendungen bietet [apprun.icu AI-Tools](https://apprun.icu/ai-tools/); darunter ist auch der Chunking Strategy Comparator.

## Implementierungs-Beispiel (LangChain)
```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Rekursives Zeichen-Chunking mit LangChain
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=512,           # Chunk-Größe in Zeichen
    chunk_overlap=50,         # Überlappung in Zeichen
    length_function=len,
    separators=["\n\n", "\n", " ", ""]  # Hierarchie der Trennzeichen
)

chunks = text_splitter.split_text(document_text)
```

**Wichtig:** `chunk_size` bezieht sich hier auf **Zeichen**, nicht Tokens! Für Token-basiertes Chunking:

```python
from langchain_text_splitters import TokenTextSplitter

text_splitter = TokenTextSplitter(
    chunk_size=512,           # Chunk-Größe in Tokens
    chunk_overlap=50          # Überlappung in Tokens
)

chunks = text_splitter.split_text(document_text)
```

## Reihenfolge der Entscheidungen

Der Dokumenttyp bestimmt den Tokenizer, die Aufgabe bestimmt Chunk-Größe und Überlappung. Die Strategie richtet sich danach, ob Semantik oder Struktur wichtiger ist. Ob die Kombination passt, zeigen A/B-Tests mit echten Daten.

---

**Weiterführende Ressourcen:**
- [LangChain Text Splitters](https://python.langchain.com/docs/modules/data_connection/document_transformers/)
- [Chunking Strategies Vergleich](https://www.pinecone.io/learn/chunking-strategies/)
- [Token vs. Character Splitting](https://cookbook.openai.com/examples/how_to_count_tokens_with_tiktoken)

---

### Abgrenzung zu verwandten Dokumenten

| Dokument | Frage |
|---|---|
| [Embeddings]({{ '/03-entwicklung/kontext-wissen/embeddings.html' | relative_url }}) | Wie werden die vorbereiteten Textstücke später semantisch repräsentiert? |
| [RAG-Konzepte]({{ '/03-entwicklung/kontext-wissen/rag-konzepte.html' | relative_url }}) | Wie wirken Chunking-Entscheidungen auf Retrieval und Antwortqualität? |
| [Transformer-Architektur]({{ '/02-architekturen/agent-architekturen.html' | relative_url }}) | Warum spielen Token überhaupt eine so zentrale Rolle für Sprachmodelle? |

---

**Version:**    1.2<br>
**Stand:** Dezember 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.
