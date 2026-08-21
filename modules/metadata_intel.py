"""
MSEC.URITY - Metadata Analysis module.
Extracts embedded metadata from a LOCAL file the operator supplies (image or PDF)
— useful for OSINT on documents/photos gathered legitimately (e.g. from a public profile).
Optional deps: Pillow (images), pypdf (PDFs). Degrades gracefully if absent.
"""
import os

try:
    from PIL import Image
    from PIL.ExifTags import TAGS
    HAS_PIL = True
except ImportError:
    HAS_PIL = False

try:
    from pypdf import PdfReader
    HAS_PYPDF = True
except ImportError:
    HAS_PYPDF = False


def _image_metadata(path):
    if not HAS_PIL:
        return {"error": "Pillow not installed (pip install Pillow)"}
    try:
        img = Image.open(path)
        data = {"format": img.format, "size": img.size, "mode": img.mode}
        exif = img.getexif()
        if exif:
            readable = {}
            for tag_id, value in exif.items():
                tag = TAGS.get(tag_id, tag_id)
                readable[str(tag)] = str(value)
            data["exif"] = readable
            gps = exif.get_ifd(0x8825) if hasattr(exif, "get_ifd") else None
            if gps:
                data["gps_raw"] = {str(k): str(v) for k, v in gps.items()}
        else:
            data["exif"] = {}
        return data
    except Exception as e:
        return {"error": str(e)}


def _pdf_metadata(path):
    if not HAS_PYPDF:
        return {"error": "pypdf not installed (pip install pypdf)"}
    try:
        reader = PdfReader(path)
        meta = reader.metadata or {}
        return {
            "pages": len(reader.pages),
            "author": meta.get("/Author"),
            "creator": meta.get("/Creator"),
            "producer": meta.get("/Producer"),
            "creation_date": meta.get("/CreationDate"),
            "title": meta.get("/Title"),
        }
    except Exception as e:
        return {"error": str(e)}


def run(file_path, config, ui):
    result = {"target": file_path}

    if not os.path.isfile(file_path):
        ui.step_fail("File Access", "path not found")
        result["error"] = "file not found"
        result["summary"] = "file not found"
        return result

    ext = os.path.splitext(file_path)[1].lower()
    ui.info(f"Analyzing metadata for {os.path.basename(file_path)} ({ext})...")

    if ext in (".jpg", ".jpeg", ".png", ".tiff", ".webp"):
        data = _image_metadata(file_path)
        result["type"] = "image"
        result["metadata"] = data
        ui.step_ok("EXIF/Image Metadata", found="error" not in data)
    elif ext == ".pdf":
        data = _pdf_metadata(file_path)
        result["type"] = "pdf"
        result["metadata"] = data
        ui.step_ok("PDF Document Info", found="error" not in data)
    else:
        result["type"] = "unsupported"
        result["metadata"] = {"note": "only image and PDF metadata extraction supported"}
        ui.step_fail("Metadata Extraction", "unsupported file type")

    result["summary"] = f"type={result['type']}"
    return result
