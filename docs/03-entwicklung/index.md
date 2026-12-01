---
layout: default
title: "Entwicklung"
nav_order: 3
has_children: true
description: "Modelle, Prompts, Tools, Kontext, Loops, State und Memory"
has_toc: false
redirect_from: ["/04-agenten-implementierung/"]
---

# Entwicklung
{: .no_toc }

Ein Agentensystem entsteht aus Modellzugriff, Anweisungen, Werkzeugen, Kontext und einem kontrollierten Ablauf. Die folgenden Bereiche erklären diese Bausteine unabhängig vom verwendeten Framework.

## Themen

| Thema | Inhalt | Verantwortungsbereich / Querschnitt |
|---|---|---|
| [Modelle & Zugang]({{ '/03-entwicklung/modelle-zugang/' | relative_url }}) | Modell auswählen, Provider anbinden und Modellanpassungen einordnen. | Querschnitt Betrieb und Nachweis |
| [Prompts & Werkzeuge]({{ '/03-entwicklung/prompts-werkzeuge/' | relative_url }}) | Anweisungen formulieren, Tools einbinden und Skills wiederverwenden. | Steuerung und Ablauf · Fähigkeiten und Aktionen |
| [Kontext & Wissen]({{ '/03-entwicklung/kontext-wissen/' | relative_url }}) | Kontext aufbereiten, Dokumente erschließen und Wissen abrufen. | Kontext und Wissen |
| [Loop Engineering]({{ '/03-entwicklung/loop-engineering.html' | relative_url }}) | Schleifen mit Abbruchbedingungen, Prüfungen und Eskalation gestalten. | Steuerung und Ablauf |
| [State & Checkpoints]({{ '/03-entwicklung/state-checkpoints/' | relative_url }}) | Zustände, Persistenz, Erinnerung und Freigaben gestalten. | Steuerung und Ablauf · Kontext und Wissen |
| [Checkliste Agentensystem]({{ '/03-entwicklung/checkliste-agentensystem.html' | relative_url }}) | Entwurf und Umsetzung anhand gemeinsamer Prüfpunkte durchgehen. | alle |

## Weiterführend

Die [Framework-Guides]({{ '/04-frameworks/' | relative_url }}) zeigen die konkrete Umsetzung mit LangChain, LangGraph und weiteren Werkzeugen.
