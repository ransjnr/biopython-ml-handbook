#!/usr/bin/env python3
"""Download real datasets referenced in the course into data/raw/.

Usage:
    python scripts/download_data.py --dataset promoters
    python scripts/download_data.py --list

This is optional: the course runs fully on the synthetic files in data/sample/.
"""
import argparse, os, urllib.request

DATASETS = {
    "promoters": (
        "https://archive.ics.uci.edu/static/public/67/"
        "molecular+biology+promoter+gene+sequences.zip",
        "promoters.zip"),
    "splice": (
        "https://archive.ics.uci.edu/static/public/69/"
        "molecular+biology+splice+junction+gene+sequences.zip",
        "splice.zip"),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", choices=list(DATASETS))
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()

    if args.list or not args.dataset:
        print("Available datasets:")
        for k, (url, _) in DATASETS.items():
            print(f"  {k:<12} {url}")
        return

    url, fname = DATASETS[args.dataset]
    os.makedirs("data/raw", exist_ok=True)
    out = os.path.join("data/raw", fname)
    print(f"Downloading {args.dataset} -> {out}")
    urllib.request.urlretrieve(url, out)
    print("Done. Unzip it and explore with the Hour 4 notebook.")


if __name__ == "__main__":
    main()
