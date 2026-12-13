# Memory Explorer image downloader

This project-specific bundle searches Wikimedia Commons for the 53 catalogue records whose IDs are shared by the supplied image manifest and the current 65-record VLab catalogue. Its manifest metadata is synchronized to `src/data.js`; image filenames use the project memory IDs.

Run from the repository root on a machine with internet access:

```powershell
py tools/memory-image-downloader/download_memory_images.py
```

Limit a run while checking the setup:

```powershell
py tools/memory-image-downloader/download_memory_images.py --limit 5

# Retry specific IDs more slowly, preserving existing image results
py tools/memory-image-downloader/download_memory_images.py --delay 5 --ids lpddr,otp-rom
```

The script stores accepted images under `assets/memory-images/`, creates a local `manifest.json` for the Explorer UI, and records source URLs, creators, licences, credits, and unresolved entries in `docs/image-attribution.csv`, `docs/image-attribution.md`, and `docs/image-manual-review.md`. It also writes a downloadable ZIP and machine-readable run report alongside the script.

Only Commons results with reusable machine-readable licence metadata are downloaded. Search relevance is heuristic. Review each image before publication; this project currently retains 28 visually reviewed images and lists 25 unresolved matches in `docs/image-manual-review.md`. The downloader output is a candidate set, not an automatic accuracy guarantee. Honor each licence.
