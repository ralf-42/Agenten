---
layout: default
title: "Agenten-Frameworks im Vergleich"
parent: Frameworks
nav_order: 9
description: "Warum LangChain und LangGraph zu den besten Optionen für KI-Agenten gehören und wann spezialisierte Frameworks besser passen."
has_toc: true
---

# Agenten-Frameworks im Vergleich
{: .no_toc }

**LangChain und LangGraph gehören derzeit zu den besten Optionen für die Entwicklung von KI-Agenten.** Ihre gemeinsame Stärke zeigt sich besonders bei Anwendungen, in denen ein Agent selbstständig Werkzeuge auswählt und zugleich feste Geschäftsregeln einhalten muss. So kann ein Support-Agent selbst entscheiden, welche Informationen er zu einer Bestellung abruft. Der Ablauf legt verbindlich fest, wann eine Erstattung eine Freigabe erfordert.

Der entscheidende Vorteil ist der gemeinsame technische Unterbau. [LangChain-Agenten](https://docs.langchain.com/oss/python/langchain/agents) laufen bereits auf LangGraph. Wer mit `create_agent` startet, kann den Agenten später als Schritt in einen eigenen [LangGraph-Workflow](https://docs.langchain.com/oss/python/langgraph/overview) einbinden. Für einen gewöhnlichen Chat wäre der zusätzliche Aufwand eines selbst entworfenen Graphen meist zu hoch.

**Deep Agents und LangSmith erweitern diese Kombination in zwei Richtungen.** [Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview) baut auf LangChain und LangGraph auf. Bei einer umfangreichen Reklamation kann der Agent die Prüfung planen, Zwischenergebnisse in einem virtuellen Dateisystem ablegen und Teilaufgaben an spezialisierte Agenten delegieren.

[LangSmith](https://docs.langchain.com/langsmith/observability) macht die einzelnen Modell- und Werkzeugaufrufe in einem Ablaufprotokoll (Trace) sichtbar. Hat der Agent eine falsche Erstattung vorgeschlagen, lässt sich so prüfen, welche Bestelldaten er abgerufen hat. Der Fall kann anschließend als [Testfall für künftige Versionen](https://docs.langchain.com/langsmith/evaluation) dienen.

Für die Framework-Auswahl ist diese Arbeitsteilung ein Vorteil. Ein Team kann mit LangChain beginnen, bei Bedarf die Ablaufsteuerung in LangGraph selbst gestalten und für offene Aufgaben die vorgefertigten Planungsfunktionen von Deep Agents nutzen. LangSmith lässt sich unabhängig davon schon beim ersten Prototyp zur Fehlersuche einsetzen.

## Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Welches Framework ist die beste Wahl?

Die Empfehlungen gelten für Dezember 2026. Ausschlaggebend sind der Aufwand für den Einstieg, die Kontrolle über den Ablauf und die Integration in vorhandene Anwendungen. Die Auswahl konzentriert sich auf aktiv dokumentierte Werkzeuge mit einem konkreten Vorteil für eine häufige Entwicklungsaufgabe. Die verlinkten Projektseiten belegen die Funktionen. Die Gewichtung ist eine redaktionelle Einschätzung.

| Aufgabe | Erste Wahl | Ausschlaggebender Vorteil |
|---|---|---|
| Einen Chat-Agenten mit Werkzeugen entwickeln | **LangChain** | Die Agentenschleife ist vorgegeben. Das Team kann sich auf Werkzeuge und Antworten konzentrieren. |
| Einen Agenten umfangreiche Aufgaben selbst planen und aufteilen lassen | **Deep Agents** | Planung, Dateiablage und Delegation an Unteragenten sind bereits integriert. |
| Komplexe Dialoge und Geschäftsprozesse steuern | **LangGraph** | Verzweigungen und Freigaben sind im Graphen sichtbar. Gespeicherte Zwischenstände ermöglichen die Fortsetzung nach einer Unterbrechung. |
| Aufgaben auf spezialisierte Rollen verteilen | **CrewAI** | Rollen, Aufgaben und Übergaben lassen sich direkt beschreiben. |
| Strukturierte Ergebnisse in einem Python-Backend verarbeiten | **Pydantic AI** | Die Anwendung kann die erwarteten Datentypen festlegen und Antworten dagegen prüfen. |
| Einen Chat in eine bestehende Webanwendung integrieren | **Vercel AI SDK** | Die Oberfläche kann Antworten schrittweise anzeigen und Tool-Aufrufe darstellen. |
| Eine vollständige Agentenanwendung in TypeScript entwickeln | **Mastra** | Workflows, Gesprächsspeicher und automatisierte Bewertungen stehen im selben Framework bereit. |
| Einen Team-Chat über Tage und Freigaben hinweg fortsetzen | **eve** | Die Unterhaltung selbst bildet den dauerhaft gespeicherten Vorgang. |
| Lokale Modelle für Code-Aktionen einsetzen | **smolagents** | Python-Code und strukturierte Werkzeugaufrufe lassen sich mit demselben Modell erproben. |
| Änderungen in einem Softwareprojekt automatisieren | **Claude Agent SDK** | Dateizugriff, Bearbeitung und Testausführung sind bereits integriert. |
| Dokumentbestände für Fragen erschließen | **LlamaIndex** | Vorgefertigte Komponenten verbinden Index, Suche und Antworterzeugung. |
| Die einzelnen Stufen der Dokumentensuche optimieren | **Haystack** | Suchverfahren und Sortierung der Treffer lassen sich unabhängig prüfen und austauschen. |

**Wann lohnt sich der Wechsel zu einem eigenen Graphen?** Ein Support-Agent kann mit LangChain eine Bestellung suchen und Rückfragen beantworten. Soll er zusätzlich Erstattungen veranlassen, kann der Betrieb feste Regeln verlangen. Ab einem bestimmten Betrag muss eine zweite Person zustimmen, bei einer Ablehnung geht der Vorgang an den Support zurück. Für diese verbindlichen Pfade ist LangGraph die erste Wahl. Auch LangChain unterstützt [menschliche Freigaben](https://docs.langchain.com/oss/python/langchain/human-in-the-loop). Den Mehraufwand für einen eigenen Graphen rechtfertigen hier die unterschiedlichen Folgeprozesse.

## Alternativen zum LangChain-Ökosystem

Das Diagramm ordnet die Alternativen nach ihrem jeweiligen Schwerpunkt. Einige übernehmen die gesamte Agentensteuerung, andere ergänzen eine vorhandene Anwendung um eine einzelne Fähigkeit.

```mermaid
flowchart LR
    A["Einsatzgebiet"] --> B["Rollen und Datenprüfung"] --> C["CrewAI,<br/>Pydantic AI"]
    A --> D["Web und Chat"] --> E["Vercel AI SDK,<br/>Mastra, eve"]
    A --> F["Code ausführen"] --> G["smolagents,<br/>Claude Agent SDK"]
    A --> H["Dokumente durchsuchen"] --> I["LlamaIndex, Haystack"]
    A --> J["Anbieter und Cloud"] --> K["OpenAI Agents SDK,<br/>Google ADK, Strands,<br/>Microsoft Agent Framework"]
    classDef default fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e;
    classDef input fill:#e0e7ff,stroke:#6366f1,stroke-width:2px,color:#1e1b4b;
    classDef output fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d;
    class A input
    class C,E,G,I,K output
```

## Python-Frameworks für Rollen und strukturierte Ergebnisse

| Framework | Sprachen | Wann es passt | Was zu prüfen ist |
|---|---|---|---|
| [CrewAI](https://docs.crewai.com/en/introduction) | Python | Eine Crew verteilt Recherche und Prüfung auf Rollen. Ein Flow legt fest, wann die Ergebnisse zusammenlaufen. | Bei vielen Übergaben muss erkennbar bleiben, welche Rolle welche Quelle gesehen hat. |
| [Pydantic AI](https://ai.pydantic.dev/agents/) | Python | Ein Backend erwartet geprüfte Felder für Betrag und Währung. `UsageLimits` begrenzt Modellaufrufe oder Token-Verbrauch. | Auch ein formal gültiger Betrag kann von der Rechnung abweichen. Dafür braucht es einen fachlichen Abgleich. |

**Auswahlhilfe.** CrewAI ist für einen ersten Entwurf mit klaren Rollen wie Recherche und Redaktion besonders geeignet. Wenn der Prozess für jeden Prüffall einen festen nächsten Schritt vorsieht, lässt sich diese Regel in LangGraph direkter abbilden. Für eine FastAPI-Schnittstelle mit verbindlichen Ausgabefeldern bietet Pydantic AI den kürzeren Weg.

## Webanwendungen und langlebige TypeScript-Agenten

| Werkzeug | Ausgangslage | Konsequenz für die Umsetzung |
|---|---|---|
| [Vercel AI SDK 7](https://vercel.com/changelog/ai-sdk-7) | Eine vorhandene React- oder Next.js-Anwendung soll Antworten schrittweise anzeigen und Tools aufrufen. | Die Anwendung kann ihre Oberfläche behalten. Für längere Unterbrechungen ist zu klären, wo der Ausführungszustand liegt. |
| [Mastra](https://mastra.ai/docs/evals/overview) | Das Team möchte Workflows, Gesprächsspeicher und automatisierte Bewertungen in einem TypeScript-Projekt entwickeln. | Für einen einzelnen Chat-Endpunkt werden viele dieser Bausteine kaum gebraucht. |
| [eve](https://vercel.com/blog/introducing-eve) | Ein Gespräch im Team-Chat läuft über Tage weiter. Eine Freigabe soll die wartende Sitzung fortsetzen. | Die Laufzeit muss Zwischenstände dauerhaft speichern und spätere Ereignisse der richtigen Sitzung zuordnen. |

**Auswahlhilfe.** Für eine vorhandene Weboberfläche bietet das [Vercel AI SDK](https://ai-sdk.dev/docs/introduction) einen Einstieg über einzelne Funktionen. Mastra bündelt mehr Aufgaben der Anwendungsentwicklung. Bei eve steht die Sitzung im Mittelpunkt. Hier lohnt sich ein Test, ob eine Antwort im Chat nach einem Prozessneustart den richtigen Vorgang fortsetzt.

## Code-Agenten und lokale Modelle

| Werkzeug | Sprachen | Schwerpunkt | Grenze |
|---|---|---|---|
| [smolagents](https://huggingface.co/docs/smolagents/index) | Python | Für Versuche mit offenen oder lokal betriebenen Modellen formuliert `CodeAgent` Aktionen als Python-Code. `ToolCallingAgent` erzeugt strukturierte Tool-Aufrufe. | Generierter Code braucht eine isolierte Ausführungsumgebung. Bei lokalen Modellen ist die Qualität beider Aktionsformate getrennt zu testen. |
| [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) | Python, TypeScript | Ein Entwicklungsagent soll Dateien durchsuchen, Änderungen vornehmen und Tests ausführen. | Die mitgelieferten Werkzeuge brauchen eng begrenzte Rechte. Für kurze Abfragen kann der zusätzliche Kontext teuer sein. |

**Auswahlhilfe.** Mit smolagents lässt sich am selben lokalen Modell vergleichen, ob es eine Berechnung zuverlässiger als Python-Code oder als Aufruf eines vorgegebenen Werkzeugs formuliert. Das Claude Agent SDK bietet sich an, wenn der Agent in einem bestehenden Softwareprojekt selbstständig Dateien bearbeiten und Tests starten soll.

## Dokumentensuche und RAG

Bei **Retrieval-Augmented Generation (RAG)** sucht die Anwendung zuerst passende Textstellen und übergibt sie dem Modell als Grundlage für die Antwort. Beide Bibliotheken können diese Suche als Werkzeug für einen LangChain-Agenten bereitstellen.

| Werkzeug | Sprachen | Schwerpunkt | Grenze |
|---|---|---|---|
| [LlamaIndex](https://github.com/run-llama/llama_index) | Python | Aus Vertragsdokumenten entsteht ein Index. Eine Abfragekomponente verbindet die Suche mit der Antworterzeugung. | Die Auswahl von Dokumentabschnitten, Index und Suchverfahren beeinflusst die Trefferqualität. |
| [Haystack](https://docs.haystack.deepset.ai/docs/pipelines) | Python | Eine Pipeline trennt Import, Suche, Neusortierung der Treffer und Antworterzeugung in einzeln prüfbare Komponenten. | Das Team muss Datenformate und Übergänge zwischen den Komponenten abstimmen. |

**Auswahlhilfe.** Für unterschiedliche Abfragen über denselben Dokumentbestand bietet LlamaIndex vorgefertigte Abfragekomponenten. Wenn das Team Suchverfahren und die anschließende Sortierung der Treffer unabhängig voneinander austauschen und bewerten möchte, ist Haystacks Pipeline besonders hilfreich.

## Anbieter-SDKs und Cloud-Integration

| Framework | Sprachen | Passender Einsatz | Kritische Frage |
|---|---|---|---|
| [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/models/) | Python, TypeScript | Ein Agent übergibt einen Fall an einen Spezialisten. Prüfregeln und Ablaufprotokolle begleiten die Übergabe. | Auch andere Modellanbieter sind möglich. Unterstützt der gewählte Anbieter alle benötigten Tool- und Ausgabeformate? |
| [Google ADK](https://adk.dev/) | Python, TypeScript, Go, Java, Kotlin | Ein Team betreibt Agenten mit Google Cloud und Vertex AI und bindet weitere Agentendienste an. | Sind die benötigten Funktionen in der gewählten Sprachversion verfügbar? |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | .NET, Python, [Go](https://github.com/microsoft/agent-framework-go) | Ein bestehender Microsoft-Stack soll Agenten und mehrstufige Workflows mit Foundry verbinden. | Welche gespeicherten Zustände und Werkzeugschnittstellen müssen bei der Migration übernommen werden? |
| [Strands Agents](https://strandsagents.com/latest/) | Python, TypeScript | Das Modell steuert die Tool-Auswahl. Amazon Bedrock und AgentCore passen zur vorhandenen AWS-Infrastruktur. | Welche Teile des Betriebs hängen von AWS-Diensten und deren Berechtigungen ab? |

**Auswahlhilfe.** Wenn ein Team bereits Identitäten, Berechtigungen und Überwachung in einer Cloud verwaltet, ist die Integration in diese Dienste oft wichtiger als die freie Wahl der Ablaufsteuerung. Dann empfehlen sich **Google ADK** für Vertex AI, **Microsoft Agent Framework** für .NET und Foundry sowie **Strands Agents** für Amazon Bedrock. Für gezielte Übergaben zwischen Agenten in einer bestehenden OpenAI-Anwendung ist das **OpenAI Agents SDK** die erste Wahl.

Für den Wechsel zwischen Frameworks sind zwei Schnittstellen relevant. Das [Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/getting-started/intro) bindet Werkzeuge und Datenquellen an. Das [Agent2Agent-Protokoll (A2A)](https://a2a-protocol.org/latest/) ermöglicht die Zusammenarbeit eigenständiger Agentendienste. Ob die benötigten Funktionen verfügbar sind, hängt vom jeweiligen SDK und der Sprachversion ab.

## Weiterführende Kursseiten

| Fragestellung | Vertiefung |
|---|---|
| Wie greifen Agentenschleife, Graph und Ablaufprotokoll ineinander? | [LangChain-Ökosystem]({{ '/04-frameworks/langchain-oekosystem.html' | relative_url }}) |
| Wie wird ein erster Agent mit Werkzeugen aufgebaut? | [Einsteiger LangChain]({{ '/04-frameworks/langchain/einsteiger-langchain.html' | relative_url }}) |
| Wie lassen sich Zustände und Freigaben umsetzen? | [LangGraph Best Practices]({{ '/04-frameworks/langgraph/langgraph-best-practices.html' | relative_url }}) |
| Wie plant ein Agent Teilaufgaben und delegiert sie? | [Einsteiger Deep Agents]({{ '/04-frameworks/einsteiger-deepagents.html' | relative_url }}) |
| Wie lassen sich Agentenläufe untersuchen und bewerten? | [LangSmith]({{ '/04-frameworks/langsmith/' | relative_url }}) |

---

**Version:** 1.0<br>
**Stand:** Dezember 2026<br>
**Kurs:** KI-Agenten
