"""OCR the images embedded in a .docx file.

Uses the Windows built-in OCR engine through `winocr` (no external binary and
no model download). Useful for the AX manual, whose frequency tables exist only
as screenshots.

Usage:
    python audit/ocr_docx.py "raw/AX/2.Thargoids及其机制详解/2.如何寻找Thargoids.docx"
    python audit/ocr_docx.py <docx> --mode table --out raw/AX/_ocr
    python audit/ocr_docx.py <docx> --mode rows  --out raw/AX/_ocr
    python audit/ocr_docx.py <docx> --mode text

Requires:
    pip install winocr pillow

Modes:
    text   Plain OCR text (line order as returned by the engine). Cheapest.
    rows   Words regrouped into visual rows by y coordinate, then joined with
           " | ". Close to how the original table reads.
    table  Rows split into columns by x-gap clustering, and punctuation that the
           engine pushed onto its own baseline (decimal points in "19.0%") is
           folded back into the cell above it. This is what you want for
           screenshots of tables whose digits come back as separate tokens.

Notes:
    * Windows OCR returns a flat word list with bounding boxes. Plain text output
      loses table columns; `--mode table` reconstructs them from coordinates.
    * Recognised text is a machine reading of a screenshot. Verify numbers
      against another source before putting them into the wiki as facts.
    * Statistical screenshots (NHSS spawn rates, hyperdiction matrices) are
      snapshots of a survey, not game constants; record date and location with
      any number you publish.
"""

import argparse
import io
import os
import sys
import zipfile

import winocr
from PIL import Image

DOT_GLYPHS = {".", "．", "·", "。", "，", ","}


def iter_media(docx_path):
    """Yield (name, image_bytes) for every image in the docx archive."""
    with zipfile.ZipFile(docx_path) as archive:
        for name in sorted(archive.namelist()):
            if name.startswith("word/media/") and not name.endswith("/"):
                yield name, archive.read(name)


def ocr_image(data, lang, scale=1):
    """OCR one image and return (text, words).

    Args:
        data: Raw image bytes.
        lang: Windows OCR language tag, e.g. "zh-Hans-CN" or "en-US".
        scale: Integer upscale factor before recognition, with coordinates
            divided back down afterwards. Screenshot decimals ("19.0%") are
            frequently dropped at 1x and recovered at 2x.

    Returns:
        A tuple of the joined text and a list of (x, y, w, h, text) word tuples.
    """
    image = Image.open(io.BytesIO(data)).convert("RGB")
    if scale > 1:
        image = image.resize(
            (image.width * scale, image.height * scale), Image.LANCZOS
        )
    result = winocr.recognize_pil_sync(image, lang)
    words = []
    for line in result["lines"]:
        for word in line["words"]:
            rect = word["bounding_rect"]
            words.append(
                (
                    rect["x"] / scale,
                    rect["y"] / scale,
                    rect["width"] / scale,
                    rect["height"] / scale,
                    word["text"],
                )
            )
    return result["text"], words


def layout_rows(words, y_tolerance=12):
    """Group words into visual rows by their y coordinate.

    Args:
        words: List of (x, y, w, h, text) tuples.
        y_tolerance: Max y difference for words on the same row.

    Returns:
        A list of rows, each a list of word tuples sorted left to right.
    """
    rows = []
    for word in sorted(words, key=lambda item: (item[1], item[0])):
        if rows and abs(word[1] - rows[-1][0][1]) <= y_tolerance:
            rows[-1].append(word)
        else:
            rows.append([word])
    return [sorted(row, key=lambda item: item[0]) for row in rows]


def attach_stray_punctuation(rows, dots):
    """Fold decimal points that landed on their own baseline into the row above.

    Windows OCR often emits "." of "19.0%" as a separate line at a slightly lower
    y. Left alone, those dots become a table row consisting of nothing but dots.

    Args:
        rows: Output of `layout_rows` for the non-punctuation words.
        dots: Punctuation word tuples that were held back.

    Returns:
        The same rows, with each dot appended to the row that sits above it.
    """
    if not dots or not rows:
        return rows
    heights = [row[0][3] for row in rows if row[0][3] > 0]
    typical = sorted(heights)[len(heights) // 2] if heights else 20.0
    for dot in sorted(dots, key=lambda item: item[1]):
        best_row = None
        best_gap = None
        for row in rows:
            row_y = sum(word[1] for word in row) / len(row)
            gap = dot[1] - row_y
            if -2 <= gap <= typical * 1.5 and (best_gap is None or gap < best_gap):
                best_row, best_gap = row, gap
        if best_row is not None:
            best_row.append(dot)
            best_row.sort(key=lambda item: item[0])
    return rows


def proportional_chars(word):
    """Explode a word into (centre_x, character) pairs.

    A multi-character token ("190") carries a single box, so the character
    positions are estimated by spreading them evenly across that box.

    Args:
        word: An (x, y, w, h, text) tuple.

    Returns:
        A list of (centre_x, character) tuples.
    """
    x, _, width, _, text = word
    count = max(len(text), 1)
    step = width / count
    return [(x + step * (index + 0.5), char) for index, char in enumerate(text)]


def cell_text(cell):
    """Join the words of one table cell, keeping punctuation in x order.

    Args:
        cell: A list of word tuples belonging to one cell.

    Returns:
        The cell's text with decimal points restored to their original place.
    """
    chars = []
    for word in cell:
        chars.extend(proportional_chars(word))
    chars.sort(key=lambda item: item[0])
    text = "".join(char for _, char in chars)
    text = text.replace("．", ".").replace("。", ".").replace("，", ",")
    text = text.replace("％", "%").replace(" ", "")
    return text


def split_cells(row, gap_ratio=0.9):
    """Split one visual row into cells using the horizontal gaps.

    Args:
        row: Words of one visual row, sorted left to right.
        gap_ratio: Split when the gap exceeds gap_ratio times the mean glyph
            width of the row.

    Returns:
        A list of cells, each a list of word tuples.
    """
    if not row:
        return []
    mean_width = sum(word[2] for word in row) / len(row)
    threshold = max(mean_width * gap_ratio, 4.0)
    cells = [[row[0]]]
    end = row[0][0] + row[0][2]
    for word in row[1:]:
        if word[0] - end <= threshold:
            cells[-1].append(word)
            end = max(end, word[0] + word[2])
        else:
            cells.append([word])
            end = word[0] + word[2]
    return cells


def collect_docx(target):
    """Return the .docx paths to process.

    Args:
        target: A .docx path, or a directory to walk.

    Returns:
        A sorted list of .docx paths.
    """
    if os.path.isfile(target):
        return [target]
    found = []
    for root, _, files in os.walk(target):
        for name in files:
            if name.lower().endswith(".docx") and not name.startswith("~$"):
                found.append(os.path.join(root, name))
    return sorted(found)


def dump_path(out_dir, docx_path, media_name):
    """Build the output path for one OCR dump.

    Args:
        out_dir: Root output directory.
        docx_path: The source .docx.
        media_name: The image name inside the archive, e.g. "word/media/image3.png".

    Returns:
        A .txt path that includes the book folder so identical chapter names in
        different books do not overwrite each other.
    """
    stem = os.path.splitext(os.path.basename(docx_path))[0]
    book = os.path.basename(os.path.dirname(docx_path))
    suffix = os.path.splitext(os.path.basename(media_name))[0]
    return os.path.join(out_dir, f"{book}__{stem}__{suffix}.txt")


def main(argv):
    """Run the CLI.

    Args:
        argv: Command-line arguments without the script name.

    Returns:
        Process exit code.
    """
    parser = argparse.ArgumentParser(description="OCR images embedded in a .docx")
    parser.add_argument("docx", help="Path to a .docx file, or a folder with --batch")
    parser.add_argument(
        "--batch", action="store_true", help="Treat the argument as a folder to walk"
    )
    parser.add_argument("--lang", default="zh-Hans-CN", help="Windows OCR language tag")
    parser.add_argument("--mode", choices=("text", "rows", "table"), default="table")
    parser.add_argument("--gap", type=float, default=0.9, help="Column split ratio")
    parser.add_argument(
        "--scale",
        type=int,
        default=2,
        help="Upscale factor before recognition (1 disables). 2 recovers decimals "
        "that 1x drops in small screenshot text.",
    )
    parser.add_argument(
        "--keep-dots", action="store_true", help="Do not fold stray decimal points"
    )
    parser.add_argument("--out", help="Directory for .txt dumps (default: print only)")
    args = parser.parse_args(argv)

    if args.out:
        os.makedirs(args.out, exist_ok=True)
    targets = collect_docx(args.docx) if args.batch else [args.docx]
    for docx_path in targets:
        for name, data in iter_media(docx_path):
            text, words = ocr_image(data, args.lang, args.scale)
            if args.mode == "text" or args.keep_dots:
                rows = layout_rows(words)
            else:
                main_words = [
                    word
                    for word in words
                    if word[4].strip() and word[4].strip() not in DOT_GLYPHS
                ]
                dots = [word for word in words if word[4].strip() in DOT_GLYPHS]
                rows = attach_stray_punctuation(layout_rows(main_words), dots)
            if args.mode == "text":
                body = text
            elif args.mode == "rows":
                body = "\n".join(" | ".join(word[4] for word in row) for row in rows)
            else:
                lines = []
                for row in rows:
                    cells = [cell_text(cell) for cell in split_cells(row, args.gap)]
                    lines.append(" | ".join(cells))
                body = "\n".join(line for line in lines if line.strip())
            if args.batch:
                print(f"{docx_path} :: {name}")
            else:
                print(f"===== {name}")
            if not args.out:
                print(body)
                print()
                continue
            path = dump_path(args.out, docx_path, name)
            header = f"# {docx_path} :: {name}\n"
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(header + body + "\n")
            print(f"  -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
