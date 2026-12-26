#!/usr/bin/env python3
"""Retrieve and verify the catalogues from the authors' electronic supplement."""
import csv
from hashlib import sha256
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.request import urlopen


def main():
    root = Path(__file__).resolve().parent
    destination = root / "catalogues"
    destination.mkdir(exist_ok=True)
    with (root / "CATALOGUE_SOURCES.tsv").open(newline="") as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    if {int(row["size"]) for row in rows} != set(range(36, 41)) or len(rows) != 5:
        raise ValueError("expected catalogues for sizes 36 through 40")
    for row in rows:
        size = int(row["size"])
        url = f"https://users.aalto.fi/~pat/opt/{size}.txt"
        if row["url"] != url:
            raise ValueError(f"unexpected catalogue URL for size {size}")
        file = destination / f"obk_{size}.txt"
        if file.is_file() and sha256(file.read_bytes()).hexdigest() == row["sha256"]:
            print(f"verified: {file.name}")
            continue
        with urlopen(url, timeout=30) as response:
            data = response.read(3_000_001)
        if len(data) > 3_000_000 or sha256(data).hexdigest() != row["sha256"]:
            raise ValueError(f"catalogue hash or size mismatch at {url}")
        if data.split(maxsplit=2)[:2] != [row["classes"].encode(), b"9"]:
            raise ValueError(f"unexpected catalogue header at {url}")
        with NamedTemporaryFile(dir=destination, delete=False) as temporary:
            temporary.write(data)
        Path(temporary.name).replace(file)
        print(f"downloaded and verified: {file.name}")


if __name__ == "__main__":
    main()
