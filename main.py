import os
import argparse
from pathlib import Path
from PIL import Image
from PIL.ExifTags import TAGS
from datetime import datetime, timedelta, timezone
import struct


# ------------------------------------------------------------
# FOTO-EXIF AUSLESEN
# ------------------------------------------------------------
def extract_exif_datetime(path):
    try:
        with Image.open(path) as img:
            exif = img.getexif()
            if not exif:
                return None

            exif_data = {TAGS.get(tag, tag): value for tag, value in exif.items()}

            for key in ["DateTimeOriginal", "DateTimeDigitized", "DateTime"]:
                if key in exif_data:
                    raw = exif_data[key]
                    try:
                        return datetime.strptime(raw, "%Y:%m:%d %H:%M:%S")
                    except ValueError:
                        pass
            return None
    except Exception:
        return None


# ------------------------------------------------------------
# VIDEO-DATUM AUS MOV/MP4 LESEN (mvhd Atom)
# ------------------------------------------------------------
def extract_video_datetime(path):
    try:
        with open(path, "rb") as f:
            data = f.read()

        QT_EPOCH = datetime(1904, 1, 1, tzinfo=timezone.utc)

        mvhd_pos = data.find(b"mvhd")
        if mvhd_pos == -1:
            return None

        version = data[mvhd_pos + 4]

        if version == 0:
            creation_time = struct.unpack(">I", data[mvhd_pos + 8 : mvhd_pos + 12])[0]
        else:
            creation_time = struct.unpack(">Q", data[mvhd_pos + 8 : mvhd_pos + 16])[0]

        dt = (QT_EPOCH + timedelta(seconds=creation_time)).astimezone()
        return dt
    except:
        return None


# ------------------------------------------------------------
# DATEINAMEN GENERIEREN
# ------------------------------------------------------------
def generate_new_name(dt, ext, target_dir, prefix):
    base = dt.strftime("%Y-%m-%d_%H-%M-%S")
    if prefix:
        base = f"{prefix}_{base}"

    new_name = f"{base}{ext}"
    counter = 1

    while (target_dir / new_name).exists():
        new_name = f"{base}_{counter}{ext}"
        counter += 1

    return new_name


# ------------------------------------------------------------
# HAUPTFUNKTION
# ------------------------------------------------------------
def rename_media(folder, prefix=None):
    folder = Path(folder)

    for file in folder.iterdir():
        if not file.is_file():
            continue

        ext = file.suffix.lower()

        if ext in [".jpg", ".jpeg", ".png", ".heic", ".tiff", ".dng"]:
            dt = extract_exif_datetime(file)
        elif ext in [".mov", ".mp4"]:
            dt = extract_video_datetime(file)
        else:
            continue

        if not dt:
            print(f"⚠️ Kein Datum gefunden: {file.name}")
            continue

        new_name = generate_new_name(dt, ext, folder, prefix)
        new_path = folder / new_name

        print(f"→ {file.name}  →  {new_name}")
        file.rename(new_path)


# ------------------------------------------------------------
# COMMAND LINE INTERFACE
# ------------------------------------------------------------
if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Benennung von Fotos/Videos nach EXIF/QuickTime-Datum"
    )
    parser.add_argument("path", type=str, help="Pfad zum Ordner mit Medien")
    parser.add_argument(
        "--prefix",
        type=str,
        default=None,
        help="Optionaler Prefix wie 'Anna_Geburtstag'",
    )

    args = parser.parse_args()
    rename_media(args.path, args.prefix)
