#!/usr/bin/env python3
"""Collect geotagged street-level reference images from KartaView.

KartaView's public imagery is licensed CC BY-SA 4.0. Keep source IDs,
contributors, capture dates and attribution with every downloaded image.
This collector deliberately does not access Google Maps/Earth imagery.

Example:
  python collect_kartaview_imagery.py \
    --route ./floripa-route-gps.sample.json \
    --out ./references/florianopolis --spacing-m 350 --max-photos 120

The route's ground targets are sampled in geographic space. Only the public
KartaView API is queried; image files are fetched from URLs returned by it.
"""
from __future__ import annotations

import argparse
import json
import logging
import math
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlparse
from urllib.request import Request, urlopen

API_BASE = "https://api.kartaview.org/2.0"
USER_AGENT = "tsagents-geospatial-reference-collector/1.0 (+https://github.com/Tiagocxs1/tsagents-skills)"
LICENSE = "CC BY-SA 4.0"
LICENSE_URL = "https://creativecommons.org/licenses/by-sa/4.0/"
TERMS_URL = "https://kartaview.org/terms"
MAX_RESPONSE_BYTES = 30 * 1024 * 1024


def haversine_m(a: tuple[float, float], b: tuple[float, float]) -> float:
    """Distance between (lat, lon) pairs, in metres."""
    radius = 6_371_008.8
    lat1, lon1 = map(math.radians, a)
    lat2, lon2 = map(math.radians, b)
    dlat, dlon = lat2 - lat1, lon2 - lon1
    h = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return 2 * radius * math.asin(min(1.0, math.sqrt(h)))


def route_ground_points(route: dict, use_camera_positions: bool = False) -> list[tuple[float, float]]:
    waypoints = route.get("waypoints")
    if not isinstance(waypoints, list) or len(waypoints) < 2:
        raise ValueError("Route must contain at least two waypoints.")
    points: list[tuple[float, float]] = []
    key = "position" if use_camera_positions else "target"
    for waypoint in waypoints:
        item = waypoint.get(key)
        if not isinstance(item, dict):
            raise ValueError(f"Each waypoint must contain a {key} object.")
        lat, lon = float(item["latitude"]), float(item["longitude"])
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            raise ValueError("Route contains invalid latitude/longitude.")
        points.append((lat, lon))
    return points


def sample_route(points: list[tuple[float, float]], spacing_m: float, max_samples: int = 90) -> list[tuple[float, float]]:
    """Interpolate route points at approximately even ground-distance intervals."""
    if spacing_m <= 0:
        raise ValueError("spacing_m must be positive.")
    if len(points) < 2:
        raise ValueError("At least two route points are required.")
    sampled: list[tuple[float, float]] = [points[0]]
    for start, end in zip(points, points[1:]):
        distance = haversine_m(start, end)
        steps = max(1, int(math.ceil(distance / spacing_m)))
        for index in range(1, steps + 1):
            fraction = index / steps
            point = (
                start[0] + (end[0] - start[0]) * fraction,
                start[1] + (end[1] - start[1]) * fraction,
            )
            if haversine_m(sampled[-1], point) > 1:
                sampled.append(point)
                if len(sampled) > max_samples:
                    raise ValueError(
                        f"Route needs more than {max_samples} samples; increase --spacing-m."
                    )
    return sampled


def _first(item: dict, *keys, default=None):
    for key in keys:
        value = item.get(key)
        if value not in (None, ""):
            return value
    return default


def normalize_photo(raw: dict) -> dict | None:
    """Normalize the documented API response fields without inventing metadata."""
    item = dict(raw)
    for nested_key in ("data", "photo", "image"):
        nested = item.get(nested_key)
        if isinstance(nested, dict):
            item.update(nested)

    photo_id = _first(item, "id", "photoId", "photo_id")
    if photo_id is None:
        return None
    image_url = _first(item, "fileurlProc", "fileUrl", "file_url", "imageUrl", "image_url")
    parsed = urlparse(str(image_url or ""))
    if parsed.scheme != "https" or not parsed.netloc:
        image_url = None

    width = _first(item, "width", "imageWidth", "image_width")
    height = _first(item, "height", "imageHeight", "image_height")
    try:
        width = int(width) if width is not None else None
    except (TypeError, ValueError):
        width = None
    try:
        height = int(height) if height is not None else None
    except (TypeError, ValueError):
        height = None

    sequence_meta = item.get("sequence") if isinstance(item.get("sequence"), dict) else {}
    sequence = _first(item, "sequenceId", "sequence_id") or _first(sequence_meta, "id")
    contributor = _first(item, "username", "userName", "contributor", "userId") or _first(sequence_meta, "userId") or _first(item, "user")
    if isinstance(contributor, dict):
        contributor = _first(contributor, "username", "name", "id")
    contributor_label = str(contributor) if contributor is not None else "unknown contributor"

    return {
        "id": str(photo_id),
        "sequence_id": str(sequence) if sequence is not None else None,
        "sequence_index": _first(item, "sequenceIndex", "sequence_index"),
        "latitude": _first(item, "lat", "latitude"),
        "longitude": _first(item, "lng", "lon", "longitude"),
        "heading_degrees": _first(item, "heading", "compassAngle", "compass_angle"),
        "captured_at": _first(item, "shotDate", "capturedAt", "captured_at", "date"),
        "width": width,
        "height": height,
        "quality_level": _first(item, "qualityLevel", "quality_level"),
        "quality_status": _first(item, "autoImgProcessingResult", "quality_status", "qualityStatus"),
        "platform_quality_status": _first(item, "qualityStatus"),
        "contributor": str(contributor) if contributor is not None else None,
        "image_url": image_url,
        "api_record_url": f"{API_BASE}/photo/{photo_id}",
        "license": LICENSE,
        "license_url": LICENSE_URL,
        "attribution_required": True,
        "attribution_text": f"KartaView photo {photo_id} by {contributor_label} — CC BY-SA 4.0",
    }


def _api_get(url: str, timeout: int = 30, retries: int = 3) -> dict:
    last_error = None
    for attempt in range(retries):
        request = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
        try:
            with urlopen(request, timeout=timeout) as response:
                payload = response.read(MAX_RESPONSE_BYTES + 1)
                if len(payload) > MAX_RESPONSE_BYTES:
                    raise ValueError("KartaView API response exceeded the 30 MB safety limit.")
                decoded = json.loads(payload.decode("utf-8"))
                if not isinstance(decoded, dict):
                    raise ValueError("KartaView API returned a non-object JSON response.")
                return decoded
        except HTTPError as exc:
            last_error = exc
            if exc.code not in (429, 500, 502, 503, 504) or attempt == retries - 1:
                raise
            retry_after = exc.headers.get("Retry-After")
            wait = float(retry_after) if retry_after and retry_after.isdigit() else 2 ** attempt
            time.sleep(min(wait, 20))
        except (URLError, TimeoutError, json.JSONDecodeError) as exc:
            last_error = exc
            if attempt == retries - 1:
                raise
            time.sleep(2 ** attempt)
    raise RuntimeError(f"KartaView request failed: {last_error}")


def nearby_photos(lat: float, lon: float, zoom_level: int = 18) -> list[dict]:
    query = urlencode({"lat": f"{lat:.7f}", "lng": f"{lon:.7f}", "zoomLevel": zoom_level, "join": "sequence"})
    payload = _api_get(f"{API_BASE}/photo/?{query}")
    status = payload.get("status") or {}
    http_code = status.get("httpCode")
    if http_code is not None and int(http_code) >= 400:
        raise RuntimeError(f"KartaView API error {http_code}: {status.get('apiMessage', 'unknown error')}")
    result = payload.get("result") or {}
    data = result.get("data", [])
    if isinstance(data, dict):
        data = [data]
    return [photo for photo in data if isinstance(photo, dict)] if isinstance(data, list) else []


def sequence_photos(sequence_id: str, page: int = 1, items_per_page: int = 150) -> tuple[list[dict], bool]:
    """Return one page of frames from a single KartaView sequence."""
    if not str(sequence_id).strip():
        raise ValueError("sequence_id must be non-empty.")
    if page < 1:
        raise ValueError("page must be at least 1.")
    if not 1 <= items_per_page <= 150:
        raise ValueError("KartaView allows at most 150 photos per page.")

    query = urlencode({
        "sequenceId": str(sequence_id),
        "page": page,
        "itemsPerPage": items_per_page,
    })
    payload = _api_get(f"{API_BASE}/photo/?{query}")
    status = payload.get("status") or {}
    http_code = status.get("httpCode")
    if http_code is not None and int(http_code) >= 400:
        raise RuntimeError(
            f"KartaView sequence {sequence_id} API error {http_code}: "
            f"{status.get('apiMessage', 'unknown error')}"
        )
    result = payload.get("result") or {}
    data = result.get("data", [])
    if isinstance(data, dict):
        data = [data]
    photos = [photo for photo in data if isinstance(photo, dict)] if isinstance(data, list) else []
    return photos, bool(result.get("hasMoreData", False))


def expand_best_sequence(
    nearby_candidates: list[dict],
    max_photos: int,
    min_width: int,
    max_sequence_queries: int = 3,
    delay_seconds: float = 36.5,
    minimum_sequence_photos: int = 12,
) -> tuple[list[dict], list[dict], list[dict]]:
    """Expand candidate IDs into complete, internally coherent image sequences.

    Only one sequence is returned for SfM/3DGS. Nearby-photo searches identify
    relevant sequence IDs; the sequence endpoint then returns its ordered frames.
    """
    seed_counts: dict[str, int] = {}
    for raw in nearby_candidates:
        photo = normalize_photo(raw)
        if not photo or not photo.get("sequence_id"):
            continue
        sequence_id = photo["sequence_id"]
        seed_counts[sequence_id] = seed_counts.get(sequence_id, 0) + 1

    ranked_ids = sorted(seed_counts, key=lambda key: (-seed_counts[key], key))
    coverage: list[dict] = []
    rejected_all: list[dict] = []
    best_photos: list[dict] = []
    best_sequence_id = None

    for index, sequence_id in enumerate(ranked_ids[:max_sequence_queries]):
        # The public unauthenticated rate limit applies to sequence lookups too.
        if delay_seconds:
            time.sleep(delay_seconds)
        try:
            raw_photos, has_more = sequence_photos(
                sequence_id, page=1, items_per_page=min(150, max(1, max_photos))
            )
            selected, rejected = select_photos(
                raw_photos,
                max_photos=max_photos,
                max_per_sequence=max_photos,
                min_width=min_width,
            )
            selected = [
                photo for photo in selected
                if photo.get("sequence_id") == str(sequence_id)
            ]
            rejected_all.extend(rejected)
            coverage.append({
                "sequence_id": str(sequence_id),
                "nearby_seed_hits": seed_counts[sequence_id],
                "frames_returned": len(raw_photos),
                "usable_frames": len(selected),
                "has_more_data": has_more,
            })
            if len(selected) > len(best_photos):
                best_photos = selected
                best_sequence_id = str(sequence_id)
            if len(selected) >= minimum_sequence_photos:
                break
        except Exception as exc:
            coverage.append({
                "sequence_id": str(sequence_id),
                "nearby_seed_hits": seed_counts[sequence_id],
                "error": str(exc),
            })

    if best_sequence_id is not None:
        best_photos.sort(key=lambda item: (
            int(item.get("sequence_index") or 0),
            str(item.get("captured_at") or ""),
            item["id"],
        ))
    return best_photos, rejected_all, coverage


def select_photos(candidates: list[dict], max_photos: int, max_per_sequence: int, min_width: int) -> tuple[list[dict], list[dict]]:
    by_id: dict[str, dict] = {}
    rejected: list[dict] = []
    for raw in candidates:
        photo = normalize_photo(raw)
        if not photo:
            continue
        status = str(photo.get("quality_status") or "").upper()
        if any(word in status for word in ("BLURRED", "REJECTED", "INACTIVE", "HIDDEN")):
            rejected.append({"id": photo["id"], "reason": f"quality status: {status}"})
            continue
        if not photo.get("image_url"):
            rejected.append({"id": photo["id"], "reason": "no processed/original image URL"})
            continue
        if photo.get("width") is not None and photo["width"] < min_width:
            rejected.append({"id": photo["id"], "reason": f"width below {min_width}px"})
            continue
        by_id[photo["id"]] = photo

    def quality(photo: dict):
        pixels = (photo.get("width") or 0) * (photo.get("height") or 0)
        try:
            quality_level = float(photo.get("quality_level") or 0)
        except (TypeError, ValueError):
            quality_level = 0.0
        return (pixels, quality_level, photo.get("captured_at") or "")

    ordered = sorted(by_id.values(), key=quality, reverse=True)
    sequence_counts: dict[str, int] = {}
    selected = []
    for photo in ordered:
        sequence = photo.get("sequence_id") or f"photo:{photo['id']}"
        if sequence_counts.get(sequence, 0) >= max_per_sequence:
            rejected.append({"id": photo["id"], "reason": "sequence image cap"})
            continue
        selected.append(photo)
        sequence_counts[sequence] = sequence_counts.get(sequence, 0) + 1
        if len(selected) >= max_photos:
            break
    return selected, rejected


def download_image(url: str, destination: Path, timeout: int = 45) -> int:
    request = Request(url, headers={"User-Agent": USER_AGENT})
    with urlopen(request, timeout=timeout) as response:
        content_type = response.headers.get("Content-Type", "").lower()
        if not content_type.startswith("image/"):
            raise ValueError(f"Image URL returned unexpected content type: {content_type or 'unknown'}")
        data = response.read(MAX_RESPONSE_BYTES + 1)
        if not data or len(data) > MAX_RESPONSE_BYTES:
            raise ValueError("Image is empty or exceeds the 30 MB safety limit.")
    if not (data.startswith(b"\xff\xd8\xff") or data.startswith(b"\x89PNG\r\n\x1a\n") or data.startswith(b"RIFF")):
        raise ValueError("Downloaded content does not have a recognized image signature.")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)
    return len(data)


def collect(route_path: Path, output_dir: Path, spacing_m: float = 350, max_photos: int = 120,
            max_per_sequence: int = 8, min_width: int = 640, zoom_level: int = 18,
            delay_seconds: float = 36.5, metadata_only: bool = False,
            use_camera_positions: bool = False, max_sequence_queries: int = 3,
            minimum_sequence_photos: int = 12) -> dict:
    route = json.loads(route_path.read_text(encoding="utf-8"))
    source_points = route_ground_points(route, use_camera_positions)
    if delay_seconds < 36.1:
        raise ValueError("Unauthenticated KartaView access is limited to about 100 requests/hour; --delay must be at least 36.1 seconds.")
    samples = sample_route(source_points, spacing_m)
    logging.info("Sampling %d route locations from %d waypoints.", len(samples), len(source_points))

    candidates = []
    query_errors = []
    for index, (lat, lon) in enumerate(samples, start=1):
        try:
            photos = nearby_photos(lat, lon, zoom_level)
            candidates.extend(photos)
            logging.info("Sample %d/%d: %d candidates", index, len(samples), len(photos))
        except Exception as exc:
            query_errors.append({"sample": index, "latitude": lat, "longitude": lon, "error": str(exc)})
            logging.warning("Sample %d failed: %s", index, exc)
        if index < len(samples) and delay_seconds:
            time.sleep(delay_seconds)

    selected, nearby_rejected = select_photos(
        candidates, max_photos, max_per_sequence, min_width
    )
    expanded, sequence_rejected, sequence_coverage = expand_best_sequence(
        candidates,
        max_photos=max_photos,
        min_width=min_width,
        max_sequence_queries=max_sequence_queries,
        delay_seconds=delay_seconds,
        minimum_sequence_photos=minimum_sequence_photos,
    )
    if expanded:
        selected = expanded
        source_mode = "expanded_single_sequence"
        selected_sequence_id = expanded[0].get("sequence_id")
    else:
        # Keep only the strongest single seed sequence. Never blend disconnected
        # capture sequences into one COLMAP reconstruction.
        counts: dict[str, int] = {}
        for photo in selected:
            seq = photo.get("sequence_id")
            if seq:
                counts[seq] = counts.get(seq, 0) + 1
        selected_sequence_id = max(counts, key=counts.get) if counts else None
        if selected_sequence_id:
            selected = [p for p in selected if p.get("sequence_id") == selected_sequence_id]
        source_mode = "nearby_seed_fallback"
    rejected = nearby_rejected + sequence_rejected
    output_dir.mkdir(parents=True, exist_ok=True)
    image_dir = output_dir / "images"
    image_dir.mkdir(parents=True, exist_ok=True)
    downloaded_bytes = 0

    for photo in selected:
        if metadata_only:
            continue
        extension = Path(urlparse(photo["image_url"]).path).suffix.lower()
        if extension not in (".jpg", ".jpeg", ".png", ".webp"):
            extension = ".jpg"
        destination = image_dir / f"kartaview-{photo['id']}{extension}"
        try:
            photo["local_path"] = str(Path("images") / destination.name)
            photo["downloaded_bytes"] = download_image(photo["image_url"], destination)
            downloaded_bytes += photo["downloaded_bytes"]
        except Exception as exc:
            photo["download_error"] = str(exc)
            photo.pop("local_path", None)
            logging.warning("Could not download photo %s: %s", photo["id"], exc)

    manifest = {
        "schema_version": 1,
        "source": "KartaView public imagery API",
        "source_url": "https://kartaview.org/",
        "terms_url": TERMS_URL,
        "license": LICENSE,
        "license_url": LICENSE_URL,
        "attribution_policy": "Credit the image contributor and KartaView; indicate CC BY-SA 4.0. Adaptations must comply with the ShareAlike terms.",
        "collected_at_utc": datetime.now(timezone.utc).isoformat(),
        "route_file": route_path.name,
        "sampling": {
            "spacing_m": spacing_m,
            "sample_count": len(samples),
            "zoom_level": zoom_level,
            "max_photos": max_photos,
            "max_per_sequence": max_per_sequence,
            "min_width_px": min_width,
            "max_sequence_queries": max_sequence_queries,
            "minimum_sequence_photos": minimum_sequence_photos,
        },
        "sequence_selection": {
            "mode": source_mode,
            "selected_sequence_id": selected_sequence_id,
            "candidate_coverage": sequence_coverage,
        },
        "limitations": [
            "Coverage depends on community contributions; this does not guarantee complete coverage.",
            "Street-level photos may come from different dates, cameras, weather and viewpoints.",
            "Only one coherent sequence is included in images; nearby sequence IDs are expanded via the public sequence-photo endpoint.",
            "Use overlapping photos from a single coherent sequence for photogrammetry/3D Gaussian Splatting.",
            "Upscaling can hallucinate detail; retain originals and never treat generated detail as measured geometry.",
            "Review privacy and contributor attribution before publishing derived images or video.",
        ],
        "sample_locations": [{"latitude": lat, "longitude": lon} for lat, lon in samples],
        "images": selected,
        "rejected": rejected,
        "query_errors": query_errors,
        "summary": {
            "candidate_records": len(candidates),
            "selected": len(selected),
            "selected_sequence_id": selected_sequence_id,
            "sequence_query_count": len(sequence_coverage),
            "downloaded": sum(1 for photo in selected if photo.get("local_path")),
            "downloaded_bytes": downloaded_bytes,
            "failed_downloads": sum(1 for photo in selected if photo.get("download_error")),
            "rejected": len(rejected),
        },
    }
    (output_dir / "imagery-manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    logging.info("Imagery collection summary: %s", json.dumps(manifest["summary"]))
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--route", required=True, type=Path, help="GPS route JSON with waypoint targets.")
    parser.add_argument("--out", required=True, type=Path, help="Output folder for images and license manifest.")
    parser.add_argument("--spacing-m", type=float, default=350.0, help="Distance between route search points.")
    parser.add_argument("--max-photos", type=int, default=120, help="Maximum photos downloaded.")
    parser.add_argument("--max-per-sequence", type=int, default=8, help="Avoid near-duplicate frames from one sequence.")
    parser.add_argument("--min-width", type=int, default=640, help="Skip reported images narrower than this.")
    parser.add_argument("--zoom-level", type=int, choices=range(10, 22), default=18)
    parser.add_argument("--delay", type=float, default=36.5, help="Delay between public API queries (minimum 36.1s for the documented 100/hour limit).")
    parser.add_argument("--metadata-only", action="store_true", help="Catalog results without downloading image files.")
    parser.add_argument("--use-camera-positions", action="store_true", help="Sample camera positions instead of ground targets.")
    parser.add_argument("--max-sequence-queries", type=int, default=3,
                        help="Maximum coherent KartaView sequences expanded after route discovery.")
    parser.add_argument("--minimum-sequence-photos", type=int, default=12,
                        help="Minimum usable frames that qualify a sequence for SfM/3DGS.")
    args = parser.parse_args()
    if args.spacing_m < 10 or args.spacing_m > 5000:
        parser.error("--spacing-m must be between 10 and 5000.")
    if not 1 <= args.max_photos <= 1000:
        parser.error("--max-photos must be between 1 and 1000.")
    if not 1 <= args.max_per_sequence <= 150:
        parser.error("--max-per-sequence must be between 1 and 150.")
    if not 0 <= args.max_sequence_queries <= 10:
        parser.error("--max-sequence-queries must be between 0 and 10.")
    if not 1 <= args.minimum_sequence_photos <= 150:
        parser.error("--minimum-sequence-photos must be between 1 and 150.")
    if args.min_width < 0 or args.min_width > 10000:
        parser.error("--min-width must be between 0 and 10000.")
    if args.delay < 36.1 or args.delay > 3600:
        parser.error("--delay must be between 36.1 and 3600 seconds to respect the public API rate limit.")

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    collect(
        args.route, args.out, args.spacing_m, args.max_photos, args.max_per_sequence,
        args.min_width, args.zoom_level, args.delay, args.metadata_only,
        args.use_camera_positions, args.max_sequence_queries, args.minimum_sequence_photos,
    )


if __name__ == "__main__":
    main()
