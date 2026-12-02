"""
singapore_citation_validator MCP tool — v0.1.

Validates and parses Singapore legal citations: SLR · SGCA · SGHC · SGDC · SGMC · SGFC · SGHCF · MLJ.
PROVENANCE: CITED:_research/13-citation-format-primary.md (SLR · SGCA · SGHC)
PROVENANCE: CITED:_research/14-citation-format-secondary.md (MLJ regional)
"""

import re
from aibrain_singapore.core.ontology import Citation


_REPORTER_PATTERN = re.compile(
    r"^\[(?P<year>\d{4})\]\s+(?P<volume>\d+)\s+(?P<reporter>SLR|MLJ)\s+(?P<page>\d+)$"
)
_NEUTRAL_COURTS = ("SGCA", "SGHC", "SGDC", "SGMC", "SGFC", "SGHCF")
_NEUTRAL_PATTERN = re.compile(
    r"^\[(?P<year>\d{4})\]\s+(?P<court>" + "|".join(_NEUTRAL_COURTS) + r")\s+(?P<serial>\d+)$"
)


def singapore_citation_validator(citation_string: str) -> dict:
    if not isinstance(citation_string, str):
        return _to_dict(
            Citation(
                raw=str(citation_string), format="UNKNOWN", parse_notes="input was not a string"
            )
        )

    s = citation_string.strip()

    m = _REPORTER_PATTERN.match(s)
    if m:
        return _to_dict(
            Citation(
                raw=s,
                format=m.group("reporter"),
                year=int(m.group("year")),
                volume_or_court=m.group("volume"),
                page_or_serial=int(m.group("page")),
                valid=True,
            )
        )

    m = _NEUTRAL_PATTERN.match(s)
    if m:
        court = m.group("court")
        return _to_dict(
            Citation(
                raw=s,
                format=court,
                year=int(m.group("year")),
                volume_or_court=court,
                page_or_serial=int(m.group("serial")),
                valid=True,
            )
        )

    return _to_dict(
        Citation(
            raw=s,
            format="UNKNOWN",
            valid=False,
            parse_notes="no SLR/SGCA/SGHC/SGDC/SGMC/SGFC/SGHCF/MLJ match",
        )
    )


def _to_dict(c: Citation) -> dict:
    return {
        "raw": c.raw,
        "format": c.format,
        "year": c.year,
        "court_or_reporter": c.volume_or_court,
        "page_or_serial": c.page_or_serial,
        "valid": c.valid,
        "parse_notes": c.parse_notes,
    }
