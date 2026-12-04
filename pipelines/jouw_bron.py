"""Ingest-pipeline voor TODO(vul in): naam van jouw bron.

Kopie van .github/skills/nieuwe-pipeline/template.py.
Hernoem dit bestand naar pipelines/<bron>.py en pas SCHEMA en VERPLICHT aan.
De pipeline bestaat uit drie pure functies: laden, valideren en schrijven.
Ze lezen of schrijven zelf geen bestanden, databases of netwerk. Daardoor is
elke stap met een unit test te controleren. Alleen de standaardbibliotheek.
"""

from __future__ import annotations

import csv
import io
from collections.abc import Iterable, Mapping

Record = dict[str, object]

# Kolomnaam -> verwacht Python-type. Dit is het schema dat het contract vastlegt.
# TODO(vul in): kolommen en types van jouw bron
SCHEMA: dict[str, type] = {
    "id": int,
    "naam": str,
}

# Kolommen die nooit leeg (null) mogen zijn.
# TODO(vul in): verplichte kolommen van jouw bron
VERPLICHT: tuple[str, ...] = ("id",)


def laden(ruwe_tekst: str) -> list[Record]:
    """Zet ruwe CSV-tekst (met kopregel) om naar een lijst records.

    De aanroeper haalt de tekst op uit de bron. Deze functie parseert alleen.
    Lege tekst geeft een lege lijst.

    TODO(vul in): pas aan als jouw bron geen CSV levert (JSON, tabelrijen, ...).
    """
    return [dict(rij) for rij in csv.DictReader(io.StringIO(ruwe_tekst))]


def valideren(
    records: Iterable[Mapping[str, object]],
    schema: Mapping[str, type] = SCHEMA,
    verplicht: Iterable[str] = VERPLICHT,
) -> list[Record]:
    """Controleert schema en nulls, en zet waarden om naar het juiste type.

    - Elke kolom uit het schema moet aanwezig zijn, anders ValueError.
    - Een lege string of None telt als null en wordt None.
    - Een null in een verplichte kolom geeft ValueError.
    - Een waarde die niet naar het schematype om te zetten is, geeft ValueError.

    Geeft nieuwe records terug, met alleen de kolommen uit het schema.
    """
    verplicht = tuple(verplicht)
    resultaat: list[Record] = []
    for regelnummer, record in enumerate(records, start=1):
        ontbrekend = [kolom for kolom in schema if kolom not in record]
        if ontbrekend:
            raise ValueError(f"record {regelnummer}: kolommen ontbreken: {ontbrekend}")
        nieuw: Record = {}
        for kolom, type_ in schema.items():
            waarde = record[kolom]
            if waarde is None or waarde == "":
                if kolom in verplicht:
                    raise ValueError(f"record {regelnummer}: '{kolom}' is leeg")
                nieuw[kolom] = None
                continue
            try:
                nieuw[kolom] = type_(waarde)
            except (TypeError, ValueError) as fout:
                raise ValueError(
                    f"record {regelnummer}: '{kolom}' is geen {type_.__name__}: {waarde!r}"
                ) from fout
        resultaat.append(nieuw)
    return resultaat


def schrijven(records: Iterable[Mapping[str, object]], schema: Mapping[str, type] = SCHEMA) -> str:
    """Zet gevalideerde records om naar CSV-tekst in de kolomvolgorde van het schema.

    Het echte wegschrijven (bestand, tabel, bucket) gebeurt buiten deze functie.
    None wordt een leeg veld.
    """
    uitvoer = io.StringIO()
    schrijver = csv.DictWriter(uitvoer, fieldnames=list(schema), lineterminator="\n")
    schrijver.writeheader()
    for record in records:
        schrijver.writerow({kolom: ("" if record[kolom] is None else record[kolom]) for kolom in schema})
    return uitvoer.getvalue()
