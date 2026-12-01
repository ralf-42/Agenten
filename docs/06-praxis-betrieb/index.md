---
layout: default
title: "Praxis & Betrieb"
nav_order: 6
has_children: true
description: "Vom Prototyp zum betreibbaren Agentensystem"
has_toc: false
redirect_from: ["/08-deployment-betrieb/"]
---

# Praxis & Betrieb
{: .no_toc }

Diese Orientierungsseite führt vom lauffähigen Prototyp zum betreibbaren Agentensystem. Dazu gehören Infrastruktur, das Zusammenspiel der Frameworks, Projektstruktur, Deployment, das zusammengeführte Praxisprojekt des PMO-Assistenten und der Provider-Wechsel. Im Mittelpunkt stehen Meeting-Vorbereitung, Dokumentenaufbereitung, Aufgabenverfolgung sowie quellengebundene Briefings und Statusübersichten; verbindliche Projektentscheidungen bleiben beim Menschen.

## Themen

| Thema | Inhalt | Verantwortungsbereich / Querschnitt |
|---|---|---|
| [PMO-Assistent in der Praxis]({{ '/06-praxis-betrieb/pmo-assistent-praxis.html' | relative_url }}) | *Wie wird das Kursprojekt umgesetzt?* Workshop und Challenge für Meeting-Vorbereitung, Aufgabenverfolgung und Statusreporting mit Quellenbindung und menschlicher Freigabe. | alle |
| [Minimum Viable Agent Stack]({{ '/06-praxis-betrieb/minimum-viable-agent-stack.html' | relative_url }}) | *Welche Infrastruktur braucht ein Agent?* Schichten zwischen Modell, Tools, State, Evaluation und Betrieb. | andere Sicht: Infrastruktur |
| [Vom Modell zur Anwendung]({{ '/06-praxis-betrieb/vom-modell-zum-produkt-langchain-oekosystem.html' | relative_url }}) | *Wie wird aus einem Modell eine Anwendung?* Zusammenspiel von LangChain, LangGraph und LangSmith auf dem Weg zur Produktreife. | Querschnitt Betrieb und Nachweis |
| [Produktionsreife Agentenanwendung]({{ '/06-praxis-betrieb/aus-entwicklung-ins-deployment.html' | relative_url }}) | *Wie kommt ein Notebook in den Betrieb?* Projektstruktur, Konfiguration, API-Endpunkte, Docker und Skalierung. | Zugang und Oberfläche · Querschnitt Betrieb und Nachweis |
| [Migration-Analyse Provider]({{ '/06-praxis-betrieb/migration-openai-mistral.html' | relative_url }}) | *Wie wechselt man kontrolliert den Provider?* Strategien für Modellwechsel, Embeddings und Abhängigkeiten. | Querschnitt Betrieb und Nachweis |

## Weiterführend

Das [Zielbild des PMO-Assistenten]({{ '/01-einstieg/pmo-assistent.html' | relative_url }}) beschreibt Aufgaben und Grenzen des Leitprojekts. Vor der Freigabe unterstützt die [Checkliste Agentensystem]({{ '/03-entwicklung/checkliste-agentensystem.html' | relative_url }}).
