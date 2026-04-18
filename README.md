# 📸 rename_media – Ein CLI‑Tool zum chronologischen Umbenennen von Fotos & Videos

`rename_media` ist ein kleines, transparentes Python‑Kommandozeilentool, das Fotos und Videos anhand ihrer **echten Aufnahmezeit** automatisch umbenennt.  
Es funktioniert vollständig **offline**, benötigt keine externen Programme wie *exiftool* und läuft sowohl unter **macOS** als auch **Windows**.

Das Tool ist ideal, wenn Medien aus verschiedenen Quellen (iPhone, Pixel, Kamera, WhatsApp, Cloud‑Downloads) zusammengeführt werden und die Dateinamen keine chronologische Reihenfolge mehr widerspiegeln.

---

## Motivation

Moderne Smartphones vergeben kryptische Dateinamen:

- iPhone: `D3430C52-B3A4-4580-B460-C116E3C02E25_1_102_a.jpg`
- Pixel: `PXL_20260418_085845984.PORTRAIT.jpg`

Beim Kopieren über iCloud, Google Fotos oder andere Dienste gehen außerdem die Dateisystem‑Zeitstempel verloren.  
Die **Aufnahmezeit** steckt aber weiterhin zuverlässig in den **EXIF‑Metadaten** (Fotos) bzw. im **QuickTime‑Header** (Videos).

Dieses Tool:

- liest die echten Aufnahmezeitpunkte aus  
- erzeugt ein einheitliches, sortierbares Namensschema  
- funktioniert für Fotos **und** Videos  
- kann optional einen Prefix wie `Anna_Geburtstag_` hinzufügen  
- arbeitet lokal, ohne Cloud, ohne Internet, ohne externe Tools

---

## Features

- Unterstützt **Fotos**: JPG, JPEG, PNG, HEIC, TIFF, DNG  
- Unterstützt **Videos**: MOV, MP4  
- Liest EXIF‑Tags wie `DateTimeOriginal`  
- Liest QuickTime‑Metadaten aus dem `mvhd`‑Atom  
- Erzeugt Dateinamen im Format:

  ```
  2026-04-18_08-58-45.jpg
  ```

- Optionaler Prefix:

  ```
  Anna_Geburtstag_2026-04-18_08-58-45.jpg
  ```

- Automatische Konfliktlösung (`_1`, `_2`, …)  
- Keine externen Abhängigkeiten außer `Pillow`  
- Vollständig offline und transparent

---

## Installation

Python 3.8+ wird benötigt.

### Abhängigkeiten installieren:

```bash
pip install pillow
```

### Skript herunterladen:

```bash
git clone https://github.com/<dein-repo>/rename_media.git
cd rename_media
```

---

## Nutzung

Das Tool wird über die Kommandozeile aufgerufen.

### Minimal:

```bash
python rename_media.py /Pfad/zum/Ordner
```

### Mit Prefix:

```bash
python rename_media.py /Pfad/zum/Ordner --prefix Anna_Geburtstag
```

### Windows:

```powershell
python rename_media.py "C:\Users\Detlef\Pictures" --prefix Urlaub_2026
```

---

## Ergebnis

Vorher:

```
IMG_1234.JPG
D3430C52-B3A4-4580-B460-C116E3C02E25_1_102_a.jpg
PXL_20260418_085845984.jpg
IMG_5678.MOV
```

Nachher:

```
Anna_Geburtstag_2026-04-18_08-58-45.jpg
Anna_Geburtstag_2026-04-18_08-58-45_1.jpg
Anna_Geburtstag_2026-04-18_09-01-12.mov
```

Chronologisch sortierbar, unabhängig von Kamera oder Gerät.

---

## Unterstützte Formate

| Typ     | Formate                         | Methode |
|---------|----------------------------------|---------|
| Fotos   | JPG, JPEG, PNG, HEIC, TIFF, DNG | EXIF → DateTimeOriginal |
| Videos  | MOV, MP4                         | QuickTime mvhd Atom |

---

## Sicherheit & Transparenz

- Keine Internetverbindung notwendig  
- Keine Cloud‑Dienste  
- Keine externen Binärtools  
- Reiner Python‑Code, vollständig einsehbar  

---

## Lizenz
This project is licensed under the MIT License – see the LICENSE file for details.
