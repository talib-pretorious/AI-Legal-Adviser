import json
import re
from pypdf import PdfReader

PDF_PATH = "legal_data/bns.pdf"
OUTPUT_PATH = "bns.json"

reader = PdfReader(PDF_PATH)

# The Act text starts on page 16 (zero-based index 15).
full_text = "\n".join(
    (page.extract_text() or "") for page in reader.pages[15:]
)

# Detect the 358 actual sections in numerical order.
# This avoids treating footnotes and the Statement of Objects and Reasons
# as actual BNS sections.
candidates = list(re.finditer(r"(?m)^\s*(\d+)\.\s*", full_text))

selected = []
pos = 0

for expected in range(1, 359):
    found = None

    for match in candidates:
        if match.start() >= pos and int(match.group(1)) == expected:
            found = match
            break

    if found is None:
        raise ValueError(f"Could not locate section {expected}")

    selected.append(found)
    pos = found.end()


chapter_matches = list(
    re.finditer(
        r"(?m)^CHAPTER\s+([IVXLCDM]+)\s*\n\s*([^\n]+)",
        full_text
    )
)


def normalize(value):
    value = value.replace("\r", " ")
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def extract_title(block, number):
    body = re.sub(
        rf"^\s*{number}\.\s*",
        "",
        block,
        count=1
    )

    dash = re.search(r"[—–]{1,2}", body)

    if dash:
        title = body[:dash.start()]
    else:
        title = body.splitlines()[0]

    return normalize(title)


records = []

for index, start_match in enumerate(selected):

    number = int(start_match.group(1))

    start = start_match.start()

    end = (
        selected[index + 1].start()
        if index + 1 < len(selected)
        else len(full_text)
    )

    block = full_text[start:end].strip()

    # Section 358 is followed by the Statement of Objects and Reasons.
    block = re.split(
        r"\bSTATEMENT OF OBJECTS AND REASONS\b",
        block,
        maxsplit=1
    )[0].strip()

    # Remove standalone PDF page numbers.
    block = re.sub(
        r"(?m)^\s*\d{1,3}\s*$",
        "",
        block
    )

    chapter_number = None
    chapter_title = None

    for chapter in chapter_matches:

        if chapter.start() <= start:
            chapter_number = chapter.group(1)
            chapter_title = normalize(chapter.group(2))
        else:
            break

    section_title = extract_title(
        block,
        number
    )

    content = re.sub(
        rf"^\s*{number}\.\s*",
        "",
        block,
        count=1
    )

    records.append({
        "section": number,
        "section_title": section_title,
        "chapter": chapter_number,
        "chapter_title": chapter_title,
        "content": normalize(content),
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "source": "India Code"
    })


if len(records) != 358:
    raise ValueError(
        f"Expected 358 sections, found {len(records)}"
    )


with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
    json.dump(
        records,
        file,
        ensure_ascii=False,
        indent=2
    )


print(f"Created {OUTPUT_PATH}")
print(f"Sections extracted: {len(records)}")
