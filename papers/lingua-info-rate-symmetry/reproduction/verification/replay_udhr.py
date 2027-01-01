#!/usr/bin/env python3
"""Recompute the aligned Articles 1–20 measurements from the pinned NLTK ZIP."""

from collections import Counter
import gzip
import hashlib
from itertools import groupby
import json
import math
from pathlib import Path
import re
import struct
import sys


UDHR_SHA256 = "97e4c9dfa4a402f243d60b03d511afb04cf63f92f9ad1be9108b511448c329fa"
FILES = {
    "CAT": ("Catalan-Latin1", "latin-1"),
    "DEU": ("German_Deutsch-Latin1", "latin-1"),
    "ENG": ("English-Latin1", "latin-1"),
    "EUS": ("Basque_Euskara-Latin1", "latin-1"),
    "FIN": ("Finnish_Suomi-Latin1", "latin-1"),
    "FRA": ("French_Francais-Latin1", "latin-1"),
    "HUN": ("Hungarian_Magyar-UTF8", "utf-8"),
    "ITA": ("Italian-Latin1", "latin-1"),
    "KOR": ("Korean_Hankuko-UTF8", "utf-8"),
    "SPA": ("Spanish-Latin1", "latin-1"),
    "SRP": ("Serbian_Srpski-UTF8", "utf-8"),
    "TUR": ("Turkish_Turkce-UTF8", "utf-8"),
    "VIE": ("Vietnamese-UTF8", "utf-8"),
}
HEADING = re.compile(
    r"^(?:Article|Artikel|Articolo|Artículo|Madde|Члaн)\s+(?P<western>\d+)\.?$"
    r"|^(?P<suffix>\d+)\.\s*(?:atala|artikla|cikk)\.?$"
    r"|^제\s*(?P<korean>\d+)\s*조$"
    r"|^Điều\s+(?P<vietnamese>\d+):\s*",
    re.IGNORECASE,
)
# Explicit lowercase vowel set (including Latin-1, Turkish, Hungarian, Vietnamese, and Cyrillic forms)
VOWEL_CHARS = set(
    "aeiouyäöüøæåıаеиоу"
    "àáâãèéêëìíîïòóôõùúûýÿ"
    "āăąēĕėęěĩīĭįőũūŭůűųŷ"
    "ơư"
    "ạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ"
)


def hangul_nfd(word):
    """Exact Unicode algorithmic Hangul syllable NFD decomposition (U+AC00..U+D7A3)."""
    out = []
    for ch in word:
        cp = ord(ch)
        if 0xAC00 <= cp <= 0xD7A3:
            s_index = cp - 0xAC00
            l_idx = 0x1100 + s_index // 588
            v_idx = 0x1161 + (s_index % 588) // 28
            t_idx = s_index % 28
            out.append(chr(l_idx))
            out.append(chr(v_idx))
            if t_idx:
                out.append(chr(0x11A7 + t_idx))
        else:
            out.append(ch)
    return "".join(out)


def read_zip_entries(path):
    """Minimal pure-stdlib ZIP reader using struct and gzip (stored or deflated)."""
    data = path.read_bytes()
    eocd_pos = data.rfind(b"PK\x05\x06")
    if eocd_pos < 0:
        raise ValueError("Invalid ZIP archive: EOCD not found")
    _, _, _, _, total_entries, cd_size, cd_offset, _ = struct.unpack_from("<4sHHHHIIH", data, eocd_pos)
    entries = {}
    pos = cd_offset
    end = cd_offset + cd_size
    while pos < end:
        sig = data[pos:pos + 4]
        if sig != b"PK\x01\x02":
            break
        (_, _, _, _, method, _, _, crc32, comp_size, uncomp_size,
         name_len, extra_len, comment_len, _, _, _, local_offset) = struct.unpack_from("<4sHHHHHHIIIHHHHHII", data, pos)
        name = data[pos + 46:pos + 46 + name_len].decode("utf-8", errors="replace")
        pos += 46 + name_len + extra_len + comment_len
        entries[name] = (method, crc32, comp_size, uncomp_size, local_offset)
    return data, entries


def extract_zip_member(data, entries, member_name):
    method, crc32, comp_size, uncomp_size, local_offset = entries[member_name]
    _, _, _, _, _, _, _, _, _, _, lname_len, lextra_len = struct.unpack_from("<4sHHHHHIIIHH", data, local_offset)
    start = local_offset + 30 + lname_len + lextra_len
    raw = data[start:start + comp_size]
    if method == 0:
        return raw
    if method == 8:
        gz_header = b"\x1f\x8b\x08\x00\x00\x00\x00\x00\x00\x03"
        gz_trailer = struct.pack("<II", crc32, uncomp_size & 0xFFFFFFFF)
        return gzip.decompress(gz_header + raw + gz_trailer)
    raise ValueError(f"Unsupported ZIP compression method: {method}")


def article_sections(text):
    sections = []
    for line in text.splitlines():
        stripped = line.strip()
        marker = HEADING.match(stripped)
        if stripped.casefold() == "article premier":
            number, inline_body = 1, ""
        elif marker:
            number = int(next(group for group in marker.groups() if group is not None))
            inline_body = stripped[marker.end():]
        else:
            if sections:
                sections[-1].append(line)
            continue

        if number != len(sections) + 1:
            raise ValueError(f"Unexpected article heading {number}")
        if number == 21:
            return sections
        sections.append([inline_body])
    raise ValueError("Article 21 boundary is missing")


def is_vowel(character):
    return character.lower() in VOWEL_CHARS


def tokenize(lines, korean):
    chars, syllables = [], []
    text = "\n".join(lines)
    for is_letter, run in groupby(text, key=str.isalpha):
        if not is_letter:
            continue
        word = "".join(run)
        if korean:
            word = "".join(ch for ch in word if "\uac00" <= ch <= "\ud7a3")
            clusters = list(word)
            letters = hangul_nfd(word)
        else:
            letters = word.lower()
            clusters, start, i = [], 0, 0
            while i < len(letters):
                if not is_vowel(letters[i]):
                    i += 1
                    continue
                while i < len(letters) and is_vowel(letters[i]):
                    i += 1
                clusters.append(letters[start:i])
                start = i
            if start < len(letters):
                if clusters:
                    clusters[-1] += letters[start:]
                else:
                    clusters.append(letters)

        chars.extend((i == 0, ch) for i, ch in enumerate(letters))
        syllables.extend((i == 0, syl) for i, syl in enumerate(clusters))
    return chars, syllables


def entropies(streams):
    targets, reset, plain, boundary = (Counter() for _ in range(4))
    for stream in streams:
        for (_, prev), (onset, token) in zip(stream, stream[1:]):
            targets[token] += 1
            reset[(None if onset else prev, token)] += 1
            plain[(prev, token)] += 1
            boundary[((onset, prev), token)] += 1
    n = sum(targets.values())

    def conditional(joint):
        totals = Counter()
        for (context, _), count in joint.items():
            totals[context] += count
        return -math.fsum(count / n * math.log2(count / totals[context])
                          for (context, _), count in joint.items())

    h0 = -math.fsum(count / n * math.log2(count / n) for count in targets.values())
    return len(targets), h0, conditional(reset), conditional(plain), conditional(boundary)


def measure_archive(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != UDHR_SHA256:
        raise ValueError("Unexpected UDHR ZIP SHA-256")
    results = {}
    data, entries = read_zip_entries(path)
    for code, (name, encoding) in FILES.items():
        raw_bytes = extract_zip_member(data, entries, f"udhr/{name}")
        sections = article_sections(raw_bytes.decode(encoding))
        chars, syllables = zip(*(tokenize(lines, code == "KOR") for lines in sections))
        vocab, h0, hw, hu, hb = entropies(chars)
        sv, _, shw, _, shb = entropies(syllables)
        n_syl = sum(map(len, syllables))
        n_init = sum(onset for stream in syllables for onset, _ in stream)
        results[code] = {
            "articles": len(sections),
            "words": n_init,
            "syls": n_syl,
            "p_init_syl": round(n_init / n_syl, 4),
            "chars": sum(map(len, chars)),
            "chr_vocab": vocab,
            "chr_H0": round(h0, 4),
            "chr_Hw": round(hw, 4),
            "chr_Hc1": round(hu, 4),
            "chr_Hcb": round(hb, 4),
            "chr_leak_Hw_minus_Hcb": round(hw - hb, 4),
            "chr_bnd_gain_Hc1_minus_Hcb": round(hu - hb, 4),
            "chr_incomp_Hw_minus_Hc1": round(hw - hu, 4),
            "syl_vocab": sv,
            "syl_Hw": round(shw, 4),
            "syl_Hcb": round(shb, 4),
        }
    return results


def self_check():
    """Offline self-check when external udhr.zip is not supplied."""
    sample_latin = "\n".join(
        f"Article {i}\nAll human beings are born free and equal in dignity and rights."
        for i in range(1, 22)
    )
    secs = article_sections(sample_latin)
    if len(secs) != 20:
        raise ValueError(f"Expected 20 synthetic sections, got {len(secs)}")
    chars, syls = zip(*(tokenize(lines, False) for lines in secs))
    vocab, h0, hw, hu, hb = entropies(chars)
    if not (hb <= hw + 1e-12 and hb <= hu + 1e-12 and h0 > 0.0 and vocab > 0):
        raise ValueError("Synthetic entropy sanity bounds failed")

    sample_kor = "\n".join(f"제 {i} 조\n모든 사람은 태어날 때부터 자유롭다." for i in range(1, 22))
    ksecs = article_sections(sample_kor)
    if len(ksecs) != 20:
        raise ValueError(f"Expected 20 Korean synthetic sections, got {len(ksecs)}")
    kchars, ksyls = zip(*(tokenize(lines, True) for lines in ksecs))
    kvocab, kh0, khw, khu, khb = entropies(kchars)
    if not (khb <= khw + 1e-12 and khb <= khu + 1e-12 and kh0 > 0.0 and kvocab > 0):
        raise ValueError("Synthetic Korean entropy sanity bounds failed")

    witness_path = Path(__file__).resolve().parent.parent / "witnesses" / "lingua_ir_symmetry_results.json"
    if not witness_path.is_file():
        raise ValueError(f"Missing witness file: {witness_path}")
    witness = json.loads(witness_path.read_text(encoding="utf-8"))
    if len(witness.get("udhr_aligned_13", {})) != len(FILES):
        raise ValueError("Witness udhr_aligned_13 language count mismatch")

    return {
        "mode": "self_check",
        "udhr_languages_configured": len(FILES),
        "udhr_sha256_pinned": UDHR_SHA256,
        "synthetic_latin_articles": len(secs),
        "synthetic_korean_articles": len(ksecs),
        "entropy_bounds_ok": True,
        "witness_file_verified": witness_path.name,
    }


def main():
    import argparse
    parser = argparse.ArgumentParser(
        description="Recompute aligned UDHR Articles 1-20 measurements or run offline self-check."
    )
    parser.add_argument(
        "udhr_zip",
        nargs="?",
        type=Path,
        default=None,
        help="Optional path to pinned udhr.zip archive.",
    )
    args = parser.parse_args(sys.argv[1:])
    if args.udhr_zip is not None:
        print(json.dumps(measure_archive(args.udhr_zip), indent=2))
    else:
        print(json.dumps(self_check(), indent=2))


if __name__ == "__main__":
    main()
