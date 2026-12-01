"""Read the actual WebP XMP rights property used by Check 442.

Bounded metadata reader: RIFF chunk boundaries, one advertised XMP chunk and
the canonical dc:rights language-alternative shape. This does not decode the
image or validate every XMP property or RDF serialization.
Sources: https://developers.google.com/speed/webp/docs/riff_container
and https://developer.adobe.com/xmp/docs/xmp-specifications/ (Part 1).
"""
import xml.etree.ElementTree as ET

RDF = "{http://www.w3.org/1999/02/22-rdf-syntax-ns#}"
DC = "{http://purl.org/dc/elements/1.1/}"
LANG = "{http://www.w3.org/XML/1998/namespace}lang"


def _xmp_chunk(data: bytes) -> bytes:
    if len(data) < 12 or data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        raise ValueError("missing RIFF/WEBP header")
    if int.from_bytes(data[4:8], "little") != len(data) - 8:
        raise ValueError("RIFF size does not match file size")
    pos, chunks = 12, []
    while pos < len(data):
        if pos + 8 > len(data):
            raise ValueError("truncated RIFF chunk header")
        name = data[pos:pos + 4]
        size = int.from_bytes(data[pos + 4:pos + 8], "little")
        end = pos + 8 + size
        if end + size % 2 > len(data):
            raise ValueError("RIFF chunk exceeds file boundary")
        if size % 2 and data[end] != 0:
            raise ValueError("nonzero RIFF padding")
        chunks.append((name, data[pos + 8:end]))
        pos = end + size % 2
    extended = [body for name, body in chunks if name == b"VP8X"]
    if len(extended) != 1 or len(extended[0]) != 10 or chunks[0][0] != b"VP8X":
        raise ValueError("expected one leading VP8X feature header")
    if not extended[0][0] & 4:
        raise ValueError("VP8X does not advertise XMP metadata")
    xmp = [body for name, body in chunks if name == b"XMP "]
    # Multiple chunks can be ignored differently by readers. This repository
    # requires one unambiguous metadata packet, rather than silently selecting.
    if len(xmp) != 1:
        raise ValueError("expected exactly one top-level XMP chunk")
    return xmp[0]


def _rights_text(payload: bytes) -> str:
    try:
        root = ET.fromstring(payload)
    except (ET.ParseError, ValueError, LookupError) as exc:
        raise ValueError("XMP XML cannot be parsed") from exc
    if root.tag == "{adobe:ns:meta/}xmpmeta":
        if len(root) != 1 or root[0].tag != RDF + "RDF":
            raise ValueError("expected one RDF element in XMP wrapper")
        root = root[0]
    if root.tag != RDF + "RDF" or any(child.tag != RDF + "Description" for child in root):
        raise ValueError("unsupported XMP RDF root or description")
    # XMP Part 1 allows properties to be split over top-level descriptions.
    # Tolerate absent/empty AboutURI alongside one identical nonempty value.
    subjects = {child.get(RDF + "about") for child in root if child.get(RDF + "about")}
    if len(subjects) > 1:
        raise ValueError("conflicting XMP AboutURI values")
    if any(DC + "rights" in child.attrib for child in root):
        raise ValueError("unsupported rights attribute: language alternative required")
    rights = [child for description in root for child in description if child.tag == DC + "rights"]
    if len(rights) != 1:
        raise ValueError("expected one top-level Dublin Core rights property")
    prop = rights[0]
    if prop.attrib or (prop.text or "").strip() or len(prop) != 1 or prop[0].tag != RDF + "Alt":
        raise ValueError("unsupported rights value: expected an unqualified language alternative")
    alt = prop[0]
    if alt.attrib or (alt.text or "").strip() or (alt.tail or "").strip() or not len(alt):
        raise ValueError("empty or unsupported rights alternative")
    texts, languages = [], set()
    for index, item in enumerate(alt):
        language = item.get(LANG, "").lower()
        if (item.tag != RDF + "li" or set(item.attrib) != {LANG} or len(item)
                or not language or language in languages or (language == "x-default" and index != 0)
                or not (item.text or "").strip() or (item.tail or "").strip()):
            raise ValueError("unsupported, empty or duplicate rights language item")
        languages.add(language)
        texts.append(item.text)
    return "\n".join(texts)


def webp_rights(data: bytes) -> str:
    """Return rights text, excluding XML comments, attributes and other chunks."""
    return _rights_text(_xmp_chunk(data))


def selftest() -> list[str]:
    """Synthetic positive/negative controls for the same production reader."""
    def chunk(name, payload, padding=b"\0"):
        return name + len(payload).to_bytes(4, "little") + payload + (padding if len(payload) % 2 else b"")

    def container(chunks, flags=4):
        body = chunk(b"VP8X", bytes((flags,)) + b"\0" * 9) + b"".join(chunks)
        return b"RIFF" + (len(body) + 4).to_bytes(4, "little") + b"WEBP" + body

    xml = (b'<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF '
           b'xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" '
           b'xmlns:dc="http://purl.org/dc/elements/1.1/"><rdf:Description rdf:about="">'
           b'<dc:rights><rdf:Alt><rdf:li xml:lang="x-default">ACD-9.9</rdf:li></rdf:Alt>'
           b'</dc:rights></rdf:Description></rdf:RDF></x:xmpmeta>')
    good = chunk(b"XMP ", xml)
    cases = [
        ("canonical", container([good]), "ACD-9.9"),
        ("renamed prefix", container([chunk(b"XMP ", xml.replace(b"dc:", b"d:").replace(b"xmlns:dc=", b"xmlns:d="))]), "ACD-9.9"),
        ("character reference", container([chunk(b"XMP ", xml.replace(b"9.9", b"9.&#57;"))]), "ACD-9.9"),
        ("UTF16", container([chunk(b"XMP ", xml.decode().encode("utf-16"))]), "ACD-9.9"),
        ("comment ignored", container([chunk(b"XMP ", xml.replace(b"ACD-9.9", b"ACD-9.9<!-- ACD-0.0 -->"))]), "ACD-9.9"),
        ("unknown chunk ignored", container([chunk(b"ZZZZ", chunk(b"XMP ", xml.replace(b"9.9", b"0.0"))), good]), "ACD-9.9"),
        ("no actual XMP", container([chunk(b"ZZZZ", good)]), None),
        ("duplicate XMP", container([good, good]), None),
        ("unadvertised XMP", container([good], 0), None),
        ("wrong namespace", container([chunk(b"XMP ", xml.replace(b"elements/1.1/", b"elements/9.9/"))]), None),
        ("unknown encoding", container([chunk(b"XMP ", b'<?xml version="1.0" encoding="UNSUPPORTED-XMP"?>' + xml)]), None),
        ("malformed XML", container([chunk(b"XMP ", xml[:-12])]), None),
        ("wrong container", container([chunk(b"XMP ", xml.replace(b"rdf:Alt", b"rdf:Seq"))]), None),
        ("missing language", container([chunk(b"XMP ", xml.replace(b' xml:lang="x-default"', b""))]), None),
        ("empty rights", container([chunk(b"XMP ", xml.replace(b"ACD-9.9", b""))]), None),
        ("partial chunk", container([good, b"XMP "]), None),
        ("nonzero padding", container([chunk(b"XMP ", xml + (b" " if len(xml) % 2 == 0 else b""), b"x")]), None),
    ]
    failures = []
    for label, data, expected in cases:
        try:
            actual = webp_rights(data)
        except ValueError:
            actual = None
        if actual != expected:
            failures.append(label)
    return failures
