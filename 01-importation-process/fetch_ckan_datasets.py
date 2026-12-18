#!/usr/bin/env python3
"""
Fetch all public datasets from the CKAN instance at ndswidax11.test.service.tib.eu
and save each one as a pretty-printed JSON file.
"""

import argparse
import json
import os
import re
import sys
import urllib.request
import urllib.error

OUTPUT_DIR = "01-importation-process/json_importation_files/"


def ckan_get(api_base: str, action: str, **params) -> dict:
    """Call a CKAN API action and return the parsed JSON result."""
    query = "&".join(f"{k}={v}" for k, v in params.items())
    url = f"{api_base}/{action}" + (f"?{query}" if query else "")
    try:
        with urllib.request.urlopen(url, timeout=30) as resp:
            data = json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        print(f"  HTTP {e.code} for {url}", file=sys.stderr)
        raise
    except urllib.error.URLError as e:
        print(f"  Network error for {url}: {e.reason}", file=sys.stderr)
        raise

    if not data.get("success"):
        raise RuntimeError(f"CKAN error on {action}: {data.get('error')}")
    return data["result"]


def safe_filename(name: str) -> str:
    """Turn a dataset name/id into a safe filename."""
    name = re.sub(r"[^\w\-.]", "_", name)
    return name[:200] # Keep filenames reasonable


def main():
    parser = argparse.ArgumentParser(
        description="Fetch all public datasets from the CKAN instance "
                    "and save each one as a pretty-printed JSON file."
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="print per-dataset progress and file save messages",
    )
    parser.add_argument(
        "--base-url",
        required=True,
        help="CKAN base URL",
    )
    args = parser.parse_args()

    api_base = f"{args.base_url}/api/3/action"

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print("Fetching dataset list.")
    dataset_ids: list[str] = ckan_get(api_base, "package_list")
    total = len(dataset_ids)
    print(f"Found {total} public datasets. Starting download.\n")

    ok = 0
    failed = []

    for i, dataset_id in enumerate(dataset_ids, 1):

        if args.verbose:
            print(f"[{i}/{total}] {dataset_id}", end=" ... ", flush=True)
        try:
            dataset = ckan_get(api_base, "package_show", id=dataset_id)
            # Use the "name" field from the metadata itself; group into
            # sub-folders by its first 3 letters (e.g. datasets/luh/)
            dataset_name = dataset.get("name") or dataset_id
            safe_name = safe_filename(dataset_name)
            subdir = os.path.join(OUTPUT_DIR, safe_name[:3])
            os.makedirs(subdir, exist_ok=True)
            filename = os.path.join(subdir, safe_name + ".json")
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(dataset, f, indent=2, ensure_ascii=False)
            if args.verbose:
                print(f"saved → {os.path.relpath(filename, OUTPUT_DIR)}")
            ok += 1
            if not i%500: # Print status every 500 downloads
                print(f"Status: [{i}/{total}] datasets downloaded. Continuing...")
        except Exception as exc:
            print(f"FAILED ({exc})")
            failed.append(dataset_id)

    print(f"\n✓ {ok} datasets saved to '{OUTPUT_DIR}/'")
    if failed:
        print(f"✗ {len(failed)} failed: {failed}")


if __name__ == "__main__":
    main()
