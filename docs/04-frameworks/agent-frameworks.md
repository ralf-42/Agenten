---
layout: default
title: "Agenten-Frameworks im Vergleich"
parent: Frameworks
nav_order: 9
description: "Alternativen und Ergänzungen zu LangChain und LangGraph für Python, TypeScript, Dokumentensuche, Code-Agenten und Cloud-Anwendungen."
has_toc: true
---

# Agenten-Frameworks im Vergleich
{: .no_toc }

Für ein Python-Backend mit streng typisierten Antworten lohnt sich ein Blick auf **Pydantic AI**, für ein Team aus spezialisierten Agenten auf **CrewAI**. Wer bereits mit LangChain arbeitet und die Dokumentensuche verbessern möchte, kann **Haystack** oder **LlamaIndex** als eigenen Baustein einsetzen und die bestehende Ablaufsteuerung behalten.

Diese Übersicht ergänzt das [LangChain-Ökosystem]({{ '/04-frameworks/langchain-oekosystem.html' | relative_url }}). Sie bewertet eine Auswahl verfügbarer Frameworks, Bibliotheken und Entwicklungskits (SDKs) nach Einsatzgebiet, Integrationsaufwand und Grenzen. Die verlinkten Projektseiten belegen die Funktionen. Die Empfehlungen sind eine fachliche Einordnung mit Stand Dezember 2026. Über Marktanteile oder die Zahl produktiver Installationen geben die Quellen keine verlässliche Auskunft.

## Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Orientierung nach Einsatzgebiet

Als Vergleichsmaßstab dienen [LangChain 1.x](https://docs.langchain.com/oss/python/langchain/agents) und [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview). In Python verbindet LangChain mit `create_agent` ein Modell und seine Werkzeuge. LangGraph steuert die Ausführung und speichert bei entsprechender Konfiguration Zwischenstände für spätere Freigaben oder Wiederholungen.

Das Diagramm ordnet die Alternativen nach ihrem jeweiligen Schwerpunkt. Einige übernehmen die gesamte Agentensteuerung, andere ergänzen eine vorhandene Anwendung um eine einzelne Fähigkeit.

```mermaid
flowchart LR
    A["Einsatzgebiet"] --> B["Rollen und Datenprüfung"] --> C["CrewAI, AG2,<br/>Pydantic AI"]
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
| [AG2](https://github.com/ag2ai/ag2) | Python | Mehrere Agenten führen ein Gespräch, etwa um einen Lösungsvorschlag zu diskutieren und zu überarbeiten. | Gesprächsregeln und Abbruchbedingungen entscheiden darüber, wie viele Runden und Modellaufrufe entstehen. |

**Auswahlhilfe.** CrewAI eignet sich für eine Arbeitsteilung mit festen Aufgaben, AG2 für wechselnde Gesprächsbeiträge. Wenn vor allem das Datenformat an der Grenze zu einer Anwendung zählt, etwa bei einer FastAPI-Schnittstelle, ist Pydantic AI der direktere Einstieg.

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

**Auswahlhilfe.** Wer bereits Identitäten, Berechtigungen und Überwachung in einer Cloud verwaltet, sollte zuerst die Integration in diese Dienste prüfen. Für eine Anwendung mit wenigen Werkzeugen und gezielten Übergaben zwischen Agenten ist das OpenAI Agents SDK auch ohne umfassende Cloud-Plattform eine Option.

Für den Wechsel zwischen Frameworks sind zwei Schnittstellen relevant. Das [Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/getting-started/intro) bindet Werkzeuge und Datenquellen an. Das [Agent2Agent-Protokoll (A2A)](https://a2a-protocol.org/latest/) ermöglicht die Zusammenarbeit eigenständiger Agentendienste. Ob die benötigten Funktionen verfügbar sind, hängt vom jeweiligen SDK und der Sprachversion ab.

## Spezialprojekte und ältere Frameworks

| Projekt | Einordnung für die Auswahl |
|---|---|
| [MetaGPT](https://github.com/FoundationAgents/MetaGPT) | Modelliert die Rollen eines Softwareteams. Interessant für Experimente mit der Übergabe von Anforderungen, Entwürfen und Code. Für fachfremde Abläufe müssen die Rollen angepasst werden. |
| [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) | Die Plattform richtet sich an wiederkehrende Automatisierungen. Für die Einbettung in eine bestehende Anwendung ist zu prüfen, ob der Betrieb der Plattform den Aufwand rechtfertigt. |
| [Microsoft AutoGen](https://github.com/microsoft/autogen) | Das Repository ist archiviert. Für Bestandsanwendungen gibt es einen [Migrationsleitfaden zum Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/migration-guide/from-autogen). Die [Abspaltung AG2](https://github.com/ag2ai/ag2-classic/blob/main/NOTICE.md) ist ein eigenständiges Projekt. |
| [Semantic Kernel](https://github.com/microsoft/semantic-kernel) | Für bestehende Integrationen bleibt der Support des eingesetzten Pakets relevant. Für neue Projekte im Microsoft-Umfeld empfiehlt sich die Prüfung des Microsoft Agent Frameworks. |

[Nebula](https://www.nebula.gg/features/agents) und [OpenClaw](https://docs.openclaw.ai/help/faq/what-is-openclaw) adressieren einen anderen Bedarf. Nebula ist eine Plattform zum Konfigurieren von Agenten, OpenClaw ein selbst gehosteter Assistent. Beide sind vor allem dann interessant, wenn bereits verfügbare Funktionen den Anwendungsfall abdecken.

## Aussagekraft von Leistungstests

[AgentMail](https://www.agentmail.to/blog/best-ai-agent-frameworks-2026) ließ einen Rechnungsassistenten mit demselben Modell und derselben Frage jeweils zehnmal ein einziges Werkzeug aufrufen. Das Werkzeug lieferte eine vorbereitete Antwort. Die Fassung vom 8. Juli 2026 beschreibt neun Frameworks und 90 Läufe. Die erweiterte Fassung mit eve nennt zehn Frameworks und 100 Läufe. In beiden Fassungen gelangen alle Aufrufe samt Antwort.

Bei CrewAI dauerte der erste Start in dieser Testumgebung rund 28 Sekunden. Das Claude Agent SDK verbrauchte dort rund 35.000 Eingabetokens pro Lauf. Der erste Wert betrifft den Kaltstart, der zweite die Größe des mitgegebenen Kontexts. Beide hängen vom Versuchsaufbau ab. Bei den schnelleren Kandidaten machte die Wartezeit auf das Modell einen großen Teil der Gesamtdauer aus.

Für die eigene Auswahl empfiehlt sich ein Vergleich mit denselben Aufgaben, Modellzugängen und Werkzeugen. Kaltstart, Antwortzeit im laufenden Betrieb und Kosten pro erfolgreich gelöster Aufgabe sollten getrennt erfasst werden. Ein zweiter Agent lohnt sich, wenn er die Qualität gegenüber einem einzelnen Agenten messbar verbessert und der zusätzliche Aufwand vertretbar bleibt.

## Weiterführende Kursseiten

| Fragestellung | Vertiefung |
|---|---|
| Wie greifen Agentenschleife, Graph und Ablaufprotokoll ineinander? | [LangChain-Ökosystem]({{ '/04-frameworks/langchain-oekosystem.html' | relative_url }}) |
| Wie wird ein erster Agent mit Werkzeugen aufgebaut? | [Einsteiger LangChain]({{ '/04-frameworks/langchain/einsteiger-langchain.html' | relative_url }}) |
| Wie lassen sich Zustände und Freigaben umsetzen? | [LangGraph Best Practices]({{ '/04-frameworks/langgraph/langgraph-best-practices.html' | relative_url }}) |

---

**Version:** 1.0<br>
**Stand:** Dezember 2026<br>
**Kurs:** KI-Agenten
