#!/usr/bin/env python3
"""Download one reusable Wikimedia Commons image per Memory Explorer catalogue entry.

Uses only the Python standard library. Each asset is accompanied by source and
licence metadata. Run on a machine with internet access:
    py download_memory_images.py
"""
from __future__ import annotations

import argparse
import csv
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
PROJECT_ROOT = HERE.parents[1]
MANIFEST = HERE / "catalogue.json"
OUT_DIR = PROJECT_ROOT / "assets" / "memory-images"
ATTRIBUTION_CSV = PROJECT_ROOT / "docs" / "image-attribution.csv"
ATTRIBUTION_MD = PROJECT_ROOT / "docs" / "image-attribution.md"
MANUAL_REVIEW_MD = PROJECT_ROOT / "docs" / "image-manual-review.md"
REPORT_PATH = HERE / "download_report.json"
ZIP_PATH = HERE / "memory_images_pack.zip"
IMAGE_MANIFEST = OUT_DIR / "manifest.json"
API = "https://commons.wikimedia.org/w/api.php"
USER_AGENT = "MemoryTypesCharacteristicsExplorerImagePack/1.0 (educational project; contact: project maintainer) Python-urllib"
# These first automatic hits were reviewed and found misleading; require manual selection instead.
MANUAL_REVIEW_IDS = {"sram", "eeprom"}
REJECTED_FILE_TITLE_PARTS = (
    "esram_1",  # person selected for SRAM
    "eprom_chip_16504280273",  # EPROM selected for EEPROM
    "sony_memory_stick_128mb",  # NAND flash memory stick selected for EEPROM
    "dp3000_g3",  # programmer machine selected for Flash EEPROM
    "dvd_pleer",  # DVD player selected for the DVD-ROM medium
    "dvd_with_oxidised_reflective_layer",  # type-unspecified DVD selected for DVD-ROM and DVD-RW
    "dvd_r_with_data",  # DVD+R selected for DVD-RW
    "asus_24x_dvd_rw",  # optical drive selected for the DVD-RW medium
    "the_being_from_earth",  # movie case selected for BD-ROM
    "nintendo_switch_battery",  # battery selected for eMMC
    "dram_hucresinde_yuk_sizintisi_tr",  # Turkish DRAM labels
    "gddr6_bellek_yolu_ve_bant_genisligi_tr",  # Turkish GDDR labels
    "cok_cekirdekli_islemcide_onbellek_hiyerarsisi_tr",  # Turkish cache labels
    "virtual_to_physical_address_translation_tr",  # Turkish virtual-memory labels
    "reram_structure",  # Japanese ReRAM labels
)
ALLOWED_LICENSE_HINTS = (
    "creative commons attribution", "cc by", "creative commons cc0", "cc0",
    "public domain", 
)


def clean_html(value: str) -> str:
    value = re.sub(r"<br\s*/?>", " ", value or "", flags=re.I)
    value = re.sub(r"<[^>]+>", " ", value)
    return re.sub(r"\s+", " ", html.unescape(value)).strip()


def get_meta(ext: dict[str, Any], key: str) -> str:
    item = ext.get(key, {}) if isinstance(ext, dict) else {}
    if isinstance(item, dict):
        return clean_html(str(item.get("value", "")))
    return clean_html(str(item or ""))


def is_allowed_license(name: str) -> bool:
    low = (name or "").lower()
    # Do not accept non-commercial or no-derivatives licences for a public VLab asset pack.
    if "noncommercial" in low or "non-commercial" in low or "no derivatives" in low or "no-derivatives" in low:
        return False
    return any(hint in low for hint in ALLOWED_LICENSE_HINTS)


def request_json(url: str) -> dict[str, Any]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=35) as response:
        return json.loads(response.read().decode("utf-8"))


def search_commons(query: str, limit: int = 12) -> list[dict[str, Any]]:
    params = {
        "action": "query",
        "generator": "search",
        "gsrsearch": query,
        "gsrnamespace": 6,
        "gsrlimit": str(limit),
        "prop": "imageinfo",
        "iiprop": "url|extmetadata|size|mime",
        "iiurlwidth": "1400",
        "format": "json",
        "formatversion": "2",
    }
    url = API + "?" + urllib.parse.urlencode(params)
    data = request_json(url)
    return data.get("query", {}).get("pages", []) or []


def choose_candidate(pages: list[dict[str, Any]], query: str) -> dict[str, Any] | None:
    best = None
    best_score = -1
    for page in pages:
        infos = page.get("imageinfo") or []
        if not infos:
            continue
        info = infos[0]
        mime = (info.get("thumbmime") or info.get("mime") or "").lower()
        if not mime.startswith("image/"):
            continue
        ext = info.get("extmetadata") or {}
        license_name = get_meta(ext, "LicenseShortName")
        if not is_allowed_license(license_name):
            continue
        width = int(info.get("thumbwidth") or info.get("width") or 0)
        height = int(info.get("thumbheight") or info.get("height") or 0)
        if width and height and min(width, height) < 180:
            continue
        title = page.get("title", "")
        normalized_title = re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")
        if any(part in normalized_title for part in REJECTED_FILE_TITLE_PARTS):
            continue
        description = get_meta(ext, "ImageDescription")
        searchable = (title + " " + description).lower()
        tokens = [t.lower() for t in re.findall(r"[a-zA-Z0-9]+", query) if len(t) > 2 and t.lower() not in {"the", "and", "for", "with", "from", "memory", "diagram", "chip", "cell", "device"}]
        searchable_tokens = set(re.findall(r"[a-zA-Z0-9]+", searchable))
        token_hits = sum(1 for token in tokens if token in searchable_tokens)
        # Relevance is more important than resolution: a large but unrelated image is not useful.
        score = token_hits * 10
        score += min(width * height, 4_000_000) / 1_000_000 if width and height else 0
        if token_hits == 0 and tokens:
            continue
        if best is None or score > best_score:
            best, best_score = (page, info), score
    if best is None:
        return None
    page, info = best
    return {"page": page, "info": info}


def safe_extension(mime: str, url: str) -> str:
    # Wikimedia thumbnails can be PNG even when the original file is SVG.
    # Prefer the actual URL suffix (for example ``.svg.png`` -> ``.png``)
    # over the original file's MIME type.
    suffix = Path(urllib.parse.urlparse(url).path).suffix.lower()
    if suffix in {".jpg", ".jpeg", ".png", ".webp", ".gif", ".svg"}:
        return suffix
    m = (mime or "").lower()
    if "jpeg" in m or "jpg" in m:
        return ".jpg"
    if "png" in m:
        return ".png"
    if "webp" in m:
        return ".webp"
    if "gif" in m:
        return ".gif"
    if "svg" in m:
        return ".svg"
    return ".jpg"


def download(url: str, target: Path) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as response:
        data = response.read()
    if len(data) < 500:
        raise ValueError("Downloaded file is unexpectedly small")
    target.write_bytes(data)


def main() -> int:
    parser = argparse.ArgumentParser(description="Download Commons images for the Memory Explorer catalogue.")
    parser.add_argument("--limit", type=int, default=0, help="Process only the first N entries (useful for a test run).")
    parser.add_argument("--delay", type=float, default=5.0, help="Seconds between Commons searches (default: 5.0).")
    parser.add_argument("--ids", help="Comma-separated catalogue IDs to retry; existing results for other IDs are preserved.")
    args = parser.parse_args()

    entries = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if args.ids:
        requested = {item.strip() for item in args.ids.split(",") if item.strip()}
        known = {entry["id"] for entry in entries}
        unknown = requested - known
        if unknown:
            parser.error("Unknown catalogue IDs: " + ", ".join(sorted(unknown)))
        entries = [entry for entry in entries if entry["id"] in requested]
    if args.limit > 0:
        entries = entries[:args.limit]
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    rows: list[dict[str, str]] = []
    successes = 0
    for index, entry in enumerate(entries, 1):
        image_dir = OUT_DIR / re.sub(r"[^a-z0-9]+", "_", entry["category"].lower()).strip("_")
        image_dir.mkdir(parents=True, exist_ok=True)
        print(f"[{index}/{len(entries)}] {entry['name']} ...", flush=True)

        candidate = None
        used_query = ""
        errors = []
        for query in ([] if entry["id"] in MANUAL_REVIEW_IDS and not args.ids else [entry["query"], *entry.get("fallbackQueries", [])]):
            for attempt in range(3):
                try:
                    pages = search_commons(query)
                    candidate = choose_candidate(pages, query)
                    used_query = query
                    break
                except Exception as exc:
                    if "429" in str(exc) and attempt < 2:
                        backoff = max(5.0, args.delay) * (2 ** attempt)
                        print(f"  rate limited; retrying in {backoff:g}s", flush=True)
                        time.sleep(backoff)
                    else:
                        errors.append(f"{query}: {exc}")
                        break
            if candidate:
                break
            time.sleep(max(0.2, args.delay))

        row = {
            "id": entry["id"], "name": entry["name"], "category": entry["category"],
            "entityKind": entry["entityKind"], "parentId": entry.get("parentId") or "",
            "status": "missing", "localFile": "", "commonsFilePage": "", "imageURL": "",
            "creator": "", "license": "", "licenseURL": "", "credit": "",
            "description": "", "searchQueryUsed": used_query, "notes": ""
        }

        if candidate:
            page, info = candidate["page"], candidate["info"]
            ext = info.get("extmetadata") or {}
            mime = info.get("thumbmime") or info.get("mime") or "image/jpeg"
            image_url = info.get("thumburl") or info.get("url")
            file_title = page.get("title", "File:Unknown")
            filename = file_title.split(":", 1)[-1]
            target = image_dir / f"{entry['id']}{safe_extension(mime, image_url)}"
            try:
                download(image_url, target)
                successes += 1
                row.update({
                    "status": "downloaded",
                    "localFile": str(target.relative_to(PROJECT_ROOT)).replace('\\', '/'),
                    "commonsFilePage": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(file_title.replace(" ", "_"), safe=":_()"),
                    "imageURL": info.get("url", image_url),
                    "creator": get_meta(ext, "Artist"),
                    "license": get_meta(ext, "LicenseShortName"),
                    "licenseURL": get_meta(ext, "LicenseUrl"),
                    "credit": get_meta(ext, "Credit"),
                    "description": get_meta(ext, "ImageDescription"),
                    "notes": f"Commons file: {filename}; selected from licensed search results. Review visual relevance before publishing."
                })
                print(f"  downloaded: {target.relative_to(PROJECT_ROOT)} [{row['license']}]")
            except Exception as exc:
                if target.exists():
                    target.unlink()
                row["notes"] = f"Download failed: {exc}"
                print(f"  download failed: {exc}")
        else:
            row["notes"] = ("No suitable freely licensed image found automatically. See docs/image-manual-review.md. " + " | ".join(errors)).rstrip()
            if entry["id"] in MANUAL_REVIEW_IDS:
                row["notes"] += " Previous automatic image was rejected as misleading; no replacement candidate was accepted."
            print("  no suitable licensed result; marked for manual review")
        rows.append(row)

    if args.ids and ATTRIBUTION_CSV.exists():
        with ATTRIBUTION_CSV.open(newline="", encoding="utf-8-sig") as f:
            previous = {row["id"]: row for row in csv.DictReader(f)}
        previous.update({row["id"]: row for row in rows})
        all_entries = json.loads(MANIFEST.read_text(encoding="utf-8"))
        rows = [previous[entry["id"]] for entry in all_entries if entry["id"] in previous]
    successes = sum(row["status"] == "downloaded" for row in rows)

    with ATTRIBUTION_CSV.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else [])
        if rows:
            writer.writeheader()
            writer.writerows(rows)

    attribution_lines = [
        "# Image attribution and licence record",
        "",
        "Images were searched and downloaded from Wikimedia Commons. Check each file page before public use; the licence and attribution requirements are specific to each file.",
        ""
    ]
    missing_lines = ["# Images requiring manual selection", "", "Entries below were not assigned an image automatically. Rate-limited searches can be retried with `--ids` and a longer delay; otherwise select a relevant image and verify its licence manually.", ""]
    for row in rows:
        if row["status"] == "downloaded":
            attribution_lines += [
                f"## {row['name']}",
                f"- Local file: `{row['localFile']}`",
                f"- Source file page: {row['commonsFilePage']}",
                f"- Creator: {row['creator'] or 'Not specified in machine-readable metadata'}",
                f"- Licence: {row['license'] or 'Check source page'}" + (f" ({row['licenseURL']})" if row["licenseURL"] else ""),
                f"- Credit: {row['credit'] or 'See source file page'}",
                f"- Search query: {row['searchQueryUsed']}",
                ""
            ]
        else:
            q = urllib.parse.quote(entry_query := next((e['query'] for e in entries if e['id'] == row['id']), row['name']))
            if "429" in row.get("notes", ""):
                reason = "Search or download was rate limited; retry before concluding no image is available."
            elif row.get("id") in MANUAL_REVIEW_IDS:
                reason = "Replacement search found no accepted candidate; the previous automatic result was rejected as misleading."
            else:
                reason = "No accepted result; check relevance and reusable licence filters."
            missing_lines.append(f"- **{row['name']}** ? {reason} [Search Commons](https://commons.wikimedia.org/w/index.php?search={q}&title=Special:MediaSearch&type=image)")
    ATTRIBUTION_MD.write_text("\n".join(attribution_lines), encoding="utf-8")
    MANUAL_REVIEW_MD.write_text("\n".join(missing_lines) + "\n", encoding="utf-8")

    report = {
        "catalogueEntriesAttempted": len(rows),
        "imagesDownloaded": successes,
        "missingOrFailed": len(rows) - successes,
        "outputDirectory": str(OUT_DIR.relative_to(PROJECT_ROOT)).replace("\\", "/"),
        "attributionFile": str(ATTRIBUTION_CSV.relative_to(PROJECT_ROOT)).replace("\\", "/"),
    }
    REPORT_PATH.write_text(json.dumps(report, indent=2), encoding="utf-8")
    image_manifest = {
        row["id"]: {
            "name": row["name"], "src": row["localFile"],
            "commonsFilePage": row["commonsFilePage"], "creator": row["creator"],
            "license": row["license"], "licenseURL": row["licenseURL"], "credit": row["credit"]
        }
        for row in rows if row["status"] == "downloaded"
    }
    IMAGE_MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    IMAGE_MANIFEST.write_text(json.dumps({"images": image_manifest}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in [OUT_DIR, ATTRIBUTION_CSV, ATTRIBUTION_MD, MANUAL_REVIEW_MD, REPORT_PATH, MANIFEST]:
            if path.is_dir():
                for file in path.rglob("*"):
                    if file.is_file():
                        zf.write(file, file.relative_to(PROJECT_ROOT))
            elif path.exists():
                zf.write(path, path.relative_to(PROJECT_ROOT))

    print("\nFinished.")
    print(json.dumps(report, indent=2))
    print(f"ZIP created: {ZIP_PATH}")
    if successes != len(rows):
        print("Some entries need manual review; see docs/image-manual-review.md. No unrelated image was substituted automatically.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("Interrupted by user.", file=sys.stderr)
        raise SystemExit(130)
