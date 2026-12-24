---
layout: default
title: Kursordner einrichten
nav_order: 7
description: "Alle Kursdateien mit einem Klick im eigenen Google Drive ablegen"
has_toc: true
parent: "Start"
---

# Kursordner einrichten
{: .no_toc }

> [!NOTE] Kernfrage<br>
> Wie kommen die Kursdateien ins eigene Google Drive?

Ein Notebook legt alle Kursdateien im eigenen Google Drive ab. Herunterladen, Entpacken und Hochladen entfallen. Nötig sind nur ein Browser und ein Google-Konto.

---

# Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## In vier Schritten zum Kursordner

1. **Notebook öffnen:** [Kursordner einrichten in Colab öffnen](https://colab.research.google.com/github/ralf-42/Agenten/blob/main/01_notebook/M90_Kursordner_einrichten.ipynb){:target="_blank" rel="noopener"}. Falls Colab danach fragt, mit dem Google-Konto anmelden.
2. **Starten:** In der ersten Code-Zelle links auf **▶** klicken. Colab weist darauf hin, dass das Notebook von GitHub stammt. **Trotzdem ausführen** wählen.
3. **Zugriff erlauben:** **Mit Google Drive verbinden** und das eigene Konto wählen, dann die Anfragen bestätigen. Falls Google einzelne Berechtigungen auflistet, die Häkchen setzen. Das Notebook braucht den Zugriff, um den Ordner anzulegen.
4. **Warten:** Sobald **✅ Fertig!** erscheint, liegt der Ordner **Agenten** im eigenen Drive.

Die Beschriftungen können je nach Sprache und Version von Colab leicht abweichen.

## Mit dem Kurs beginnen

1. [Google Drive](https://drive.google.com/drive/my-drive){:target="_blank" rel="noopener"} und dort **Agenten** → **01_notebook** öffnen.
2. **M91_API_Keys_einrichten_und_testen.ipynb** doppelklicken und die Zugänge einrichten.
3. Danach **M01_KI_Agenten_und_Tool_Use.ipynb** öffnen.

Im Kurs immer mit den Notebooks aus diesem Ordner arbeiten. Dort bleiben Änderungen gespeichert. Den Ordner **Agenten** bitte weder umbenennen noch verschieben, weil einige Notebooks dort nach Dateien suchen.

## Wenn etwas nicht klappt

| Beobachtung | Was hilft |
|---|---|
| Der Zugriff auf Drive wurde abgelehnt oder das Fenster geschlossen. | Erneut auf **▶** klicken und alle Anfragen bestätigen. |
| Es öffnet sich kein Anmeldefenster. | Im Browser Pop-ups für `colab.research.google.com` erlauben und die Zelle erneut starten. |
| Der Ordner **Agenten** fehlt in Drive. | Die Drive-Seite neu laden. Oben rechts prüfen, ob dort dasselbe Google-Konto angemeldet ist. |
| Ein Doppelklick öffnet das Notebook nicht in Colab. | Mit der rechten Maustaste auf die Datei klicken und **Öffnen mit** → **Google Colaboratory** wählen. |
| Das Firmenkonto sperrt Colab oder Drive. | Ein privates Google-Konto verwenden, sofern das Unternehmen es erlaubt, oder bei der Kursleitung melden. |
| Es erscheint eine andere Fehlermeldung. | Die Zelle noch einmal starten. Bleibt der Fehler, der Kursleitung ein Bildschirmfoto schicken. |

## Eine Datei neu holen

Das Notebook lässt sich jederzeit noch einmal starten. Vorhandene Dateien bleiben unverändert, auch eigene Lösungen. Fehlende Dateien werden ergänzt.

Um ein Notebook im Originalzustand zurückzuholen, zuerst die eigene Fassung in Drive umbenennen, zum Beispiel in `M01_meine_loesung.ipynb`. Danach **Kursordner einrichten** erneut starten. Das Original wird dann neu angelegt.

---

**Version:** 1.0<br>
**Stand:** Dezember 2026<br>
**Kurs:** KI-Agenten. Planen. Handeln. Prüfen.
