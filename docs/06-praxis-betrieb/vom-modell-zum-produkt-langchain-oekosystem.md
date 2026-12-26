---
layout: default
title: Vom Modell zur Anwendung
parent: "Praxis & Betrieb"
nav_order: 3
description: Wie LangChain, LangGraph und LangSmith aus einem Modell eine betreibbare Agentenanwendung machen
has_toc: true
redirect_from: ["/08-deployment-betrieb/vom-modell-zum-produkt-langchain-oekosystem.html"]
---

# Vom Modell zur Anwendung
{: .no_toc }

> [!NOTE] Kernfrage<br>
> Welche Bausteine machen aus einem Modell eine produktionsreife Anwendung?

---

# Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Ein Modell allein ist noch kein Agent

Viele Entwickler beginnen mit einem großen Sprachmodell und einem einfachen Chatbot. Von diesem Prototyp bis zu einer betreibbaren Agentenanwendung ist es ein deutlicher Schritt: Ein Modell, das nur Text erzeugt, deckt Anforderungen wie Tool-Nutzung, Zustandsverwaltung, Nachvollziehbarkeit, Freigaben oder Betriebssicherheit nicht ab.

Das LangChain-Ökosystem ist ein häufig genutztes Set von Werkzeugen dafür. Es besteht im Wesentlichen aus drei Bausteinen: **LangChain** übernimmt die Integration, **LangGraph** die Ablaufsteuerung und **LangSmith** die Beobachtbarkeit.

---

## LangChain: Struktur und Verknüpfung

LangChain verbindet ein Sprachmodell mit externen Ressourcen und Tools. Ein Agent besteht hier aus Modell, Tools und einer Schleife. Damit kann ein System neben der Texterzeugung auch Informationen abrufen, APIs ansprechen oder Berechnungen ausführen.

Wiederkehrende Abläufe lassen sich mit LCEL (LangChain Expression Language) als strukturierte Chains beschreiben und werden dadurch reproduzierbar, statt nur über einzelne Prompts gesteuert zu werden. Dazu kommen wiederverwendbare Prompt-Templates und Memory-Patterns, die den Kontext von Konversationen verwalten.

---

## LangGraph: Kontrolle und Ablaufsteuerung

Einfache Agenten handeln teilweise unvorhersehbar. LangGraph beschreibt den Ablauf deshalb explizit als Graph: Aktionen werden zu Knoten (Nodes), die Übergänge zwischen ihnen zu Kanten (Edges). Das Verhalten ist so deterministisch festgelegt und lässt sich visualisieren.

Menschliche Eingriffe oder Bestätigungen lassen sich gezielt einbauen (Human-in-the-Loop), etwa als Approval-Workflow für kritische Entscheidungen. Breakpoints helfen beim Debugging. Für mehrstufige Workflows verwaltet LangGraph den State und modelliert Prüfschritte, Rücksprünge und Abbruchbedingungen explizit.

> [!WARNING] LangGraph-Einsatz<br>
> LangGraph lohnt sich besonders für Agenten mit Zustand, Verzweigungen, Freigaben oder mehreren Schritten. Für einfache lineare Chains reicht oft LangChain allein.

---

## LangSmith: Analyse und Verbesserung

LangSmith zeichnet jede Interaktion und Entscheidung des Agenten auf, einschließlich Trace-Historie und Token-Verbrauch. Auffälliges Verhalten lässt sich damit gezielt untersuchen: Stack-Traces zeigen Fehler, dazu kommen Latenz, Tokenverbrauch und fehlerhafte Tool-Aufrufe.

Traces und Ergebnisse lassen sich außerdem mit Testfällen aus Datasets vergleichen, etwa bei A/B-Tests verschiedener Prompts. Für den Betrieb sind zusätzlich Monitoring und Alerting, Kosten-Tracking und gemeinsames Debugging relevant.

---

## Vergleich mit einem Fahrzeug

Wie ein Auto mehr ist als sein Motor, braucht ein produktionsreifes KI-System mehr als ein LLM:

| Komponente | Funktion | Im Auto |
|------------|----------|---------|
| **KI-Modell** | Liefert die Antriebskraft | Der Motor |
| **LangChain** | Verbindet den Motor mit Tools | Das Fahrwerk |
| **LangGraph** | Ermöglicht Steuerung und Kontrolle | Das Cockpit |
| **LangSmith** | Dokumentiert den Betrieb und liefert Daten für Verbesserungen | Die Telemetrie |

---

## Wann welches Tool verwenden?

| Szenario | Empfohlenes Tool |
|----------|------------------|
| **Einfacher Chatbot** | LangChain allein (Chains + Memory) |
| **RAG-System** | LangChain (Retrieval + Chains) |
| **Agent mit Tools** | LangChain (create_agent) |
| **Multi-Agent-System** | LangGraph (StateGraph) |
| **Bedingte Workflows** | LangGraph (conditional edges) |
| **Human-Approval nötig** | LangGraph (interrupt) |
| **Production-Monitoring** | LangSmith (ab mehrstufigen Läufen empfohlen) |
| **Debugging komplexer Flows** | LangSmith (Traces) |
| **A/B-Testing von Prompts** | LangSmith (Datasets) |

---

## Praktisches Beispiel: Support-Agent

Ein einzelner Modellaufruf beantwortet zwar eine Frage, ist aber nicht produktionsreif:

```python
response = llm.invoke("Hilf dem Kunden mit seiner Frage")
```

Hier fehlen Tool-Integration, Nachvollziehbarkeit, Fehlerbehandlung sowie Latenz- und Kostenmessung.

Mit dem LangChain-Ökosystem wird daraus ein kontrollierter Workflow. Der Ausschnitt zeigt den Aufbau; die Node-Funktionen, `route_to_action` und `db` sind hier weggelassen.

```python
from typing import TypedDict

# LangChain: Struktur
from langchain_core.tools import tool

@tool
def lookup_order(order_id: str) -> dict:
    """Ruft Bestelldetails aus der Datenbank ab"""
    return db.get_order(order_id)

# LangGraph: Kontrolle
from langgraph.graph import StateGraph, START, END

class SupportState(TypedDict):
    question: str
    intent: str
    order: dict
    response: str

workflow = StateGraph(SupportState)
workflow.add_node("classify", classify_intent)
workflow.add_node("lookup", lookup_order_node)
workflow.add_node("respond", generate_response)
workflow.add_edge(START, "classify")
workflow.add_conditional_edges("classify", route_to_action)  # "lookup" oder "respond"
workflow.add_edge("lookup", "respond")
workflow.add_edge("respond", END)

# LangSmith: zeichnet Läufe auf, sobald Tracing aktiviert ist
agent = workflow.compile()
```

Der Workflow greift über das Tool auf die Datenbank zu und durchläuft festgelegte Schritte. LangSmith protokolliert sie als nachvollziehbare Traces und misst Latenz und Kosten.

> **Grenze:** Die drei Frameworks lohnen sich, wenn Zustand, Werkzeuge und Nachvollziehbarkeit gebraucht werden. Ein einzelner Modellaufruf ohne Werkzeuge kommt ohne sie aus und profitiert nicht von der zusätzlichen Abstraktion. Zwischen Hauptversionen ändern sich APIs (etwa beim Wechsel auf LangChain 1.0); Code und Beispiele müssen dann nachgezogen werden.

---

## Alternativen zum LangChain-Ökosystem

Andere Frameworks verfolgen ähnliche Ziele:

| Framework | Fokus | Besonderheit |
|-----------|-------|--------------|
| **LlamaIndex** | Daten-fokussiert | Optimiert für RAG und Indexierung |
| **Haystack** | Enterprise-Search | Fokus auf Dokumenten-Retrieval |
| **AutoGen** | Multi-Agent | Microsoft-Framework für Agent-Kollaboration |
| **CrewAI** | Spezialisierte Agents | Rollenbasierte Multi-Agent-Systeme |
| **Semantic Kernel** | Microsoft-Integration | .NET und Azure-optimiert |

Welches Framework passt, hängt von den spezifischen Anforderungen ab. LangChain verbindet Flexibilität und Struktur, spezialisierte Frameworks sind für bestimmte Use Cases optimiert.

---

## Vom Überblick zur Umsetzung

Diese Seite ordnet die Rollen von LangChain, LangGraph und LangSmith ein. Die technische Überführung eines Notebooks in eine deploybare Anwendung steht in [Produktionsreife Agentenanwendung](aus-entwicklung-ins-deployment.html). Anforderungen an Infrastruktur und Schichten beschreibt der [Minimum Viable Agent Stack](minimum-viable-agent-stack.html); Testsets und laufende Qualitätsmessung behandelt [Evaluation & Observability]({{ '/05-qualitaet-sicherheit/evaluation-observability.html' | relative_url }}).

---

## Weiterführende Ressourcen

### Offizielle Dokumentation
- [LangChain Docs](https://python.langchain.com/)
- [LangGraph Docs](https://langchain-ai.github.io/langgraph/)
- [LangSmith Docs](https://docs.smith.langchain.com/)

## Abgrenzung zu verwandten Dokumenten

| Dokument | Frage |
|---|---|
| [LangChain Best Practices]({{ '/04-frameworks/langchain/langchain-best-practices.html' | relative_url }}) | Welche LangChain-Konventionen gelten für produktionsnahe Anwendungen? |
| [Qualität & Sicherheit]({{ '/05-qualitaet-sicherheit/' | relative_url }}) | Wie werden LangChain-basierte Anwendungen bewertet, beobachtet und abgesichert? |

---

**Version:** 1.3<br>
**Stand:** Dezember 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.






