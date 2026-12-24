---
layout: default
title: Zuerst lesen
nav_order: 1
description: "Startkarte in vier Schritten: Zugänge, Zielbild, Landkarte, erstes Notebook"
has_toc: true
parent: "Start"
redirect_from: ["/zuerst-lesen.html"]
---

# Zuerst lesen
{: .no_toc }

> [!NOTE] Kernfrage<br>
> Womit fange ich an, und in welcher Reihenfolge?

Vier Schritte führen vom Zielbild zur ersten Python-Zelle. Schritt 1 lässt sich vorab erledigen, die Schritte 2 bis 4 gehören in den ersten Kursblock.

---

# Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## 1. Zugänge einrichten und testen

Zuerst kommen die Kursdateien ins eigene Google Drive. Die Anleitung [Kursordner einrichten]({{ '/01-einstieg/kursordner-einrichten.html' | relative_url }}) zeigt den Weg in vier Schritten.

Konten bei **OpenAI**, **Hugging Face** und **LangSmith** anlegen, die Schlüssel in Google Colab als Secrets hinterlegen und alle drei Zugänge einmal prüfen. Das Notebook **Accounts und API-Keys einrichten und testen** führt durch die Schritte: [auf GitHub ansehen](https://github.com/ralf-42/Agenten/blob/main/01_notebook/M91_API_Keys_einrichten_und_testen.ipynb) oder [in Colab öffnen](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M91_API_Keys_einrichten_und_testen.ipynb).

Dieser Schritt wird möglichst vor dem Kurs erledigt. Fehlende API-Keys halten den Einstieg mit **KI-Agenten und Tool Use** nicht auf: Die Python-Beispiele benötigen keine Modellaufrufe; fehlende Secrets werden in Colab gemeldet und abgefangen. Ein funktionierender Colab-Zugang und Netzwerkzugriff bleiben erforderlich. OpenAI- und LangSmith-Zugang müssen vor dem ersten Agentenlauf in **LangChain und erste Agenten** am Montag vor 10:45 Uhr geprüft sein; der Hugging-Face-Zugang wird vor den RAG-Grundlagen benötigt. Die vollständige Liste der Voraussetzungen steht im [Kursüberblick]({{ '/01-einstieg/kursueberblick.html#vorbereitung' | relative_url }}).

## 2. Zielbild und Fahrplan

Der [Kursüberblick]({{ '/01-einstieg/kursueberblick.html' | relative_url }}) beschreibt Ziele, Aufbau und Modulfolge. Das [Zielbild des PMO-Assistenten]({{ '/01-einstieg/pmo-assistent.html' | relative_url }}) zeigt den gemeinsamen Projektkorpus, die Aufgaben des Agenten und seine Grenzen.

Leitfrage: Was soll am Ende der Woche funktionieren — und was ausdrücklich nicht?

## 3. Die Landkarte lesen lernen

Die [Systemarchitektur]({{ '/02-architekturen/systemarchitektur.html' | relative_url }}) zeigt, woraus das Zielsystem besteht: vier Verantwortungsbereiche und zwei Querschnitte. Sie erklärt auch die farbigen Badges im Kopf jedes Notebooks — sie sagen, an welchem Teil des Systems gerade gearbeitet wird.

Eine Erwartung gehört dazu: Die Landkarte zeigt das fertige Haus. Gebaut wird im Kurs von innen nach außen — Werkzeuge und Agentenschleife zuerst, eigene Oberfläche und Evaluation später.

## 4. Erleben, dann bauen

Der Start-Reiter des [Agent Lab]({{ '/visualisierungen/agent_patterns_lab/#docs' | relative_url }}){:target="_blank" rel="noopener"} bildet dieselbe Landkarte interaktiv ab. Von dort lohnt ein Lauf unter [ReAct]({{ '/visualisierungen/agent_patterns_lab/#react' | relative_url }}){:target="_blank" rel="noopener"}: Nach dem Wechsel zur Demo oben rechts **Mock: Starkes Modell (Sim)** einstellen und den Lauf starten. Er macht die Agentenschleife sichtbar — das Modell wählt ein Werkzeug, erhält dessen Ergebnis und entscheidet erneut. Das läuft als vorbereitete Simulation ohne API-Key und ohne Kosten; im voreingestellten kleinen Mock-Modus wird dagegen ein Abbruchfall gezeigt.

Danach beginnt das Bauen im Notebook **KI-Agenten und Tool Use**: [auf GitHub ansehen](https://github.com/ralf-42/Agenten/blob/main/01_notebook/M01_KI_Agenten_und_Tool_Use.ipynb) oder [in Colab öffnen](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M01_KI_Agenten_und_Tool_Use.ipynb). Es bleibt bewusst im Bereich **Fähigkeiten und Aktionen** und schreibt reine Python-Werkzeuge mit Typen, Docstrings und Fehlerrückgaben — noch ohne Modellaufruf. Der erste Agentenlauf mit Trace folgt im nächsten Notebook.

---

## Und wenn eine Fachfrage auftaucht?

Der [Lernpfad]({{ '/01-einstieg/lernpfad.html' | relative_url }}) ist der thematische Nachschlage-Kompass: Er führt von einer konkreten Frage zu den passenden Fachartikeln und enthält die Vertiefungslinks. Er ist keine Reihenfolge für den Kurstag, sondern eine Einordnung der Dokumentation.

---

**Version:** 2.0<br>
**Stand:** Dezember 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.
