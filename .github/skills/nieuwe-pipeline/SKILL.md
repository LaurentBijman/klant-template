---
name: nieuwe-pipeline
description: "Bouwt een nieuwe ingest-pipeline volgens onze standaard. Gebruik bij: nieuwe bron, ingest, pipeline toevoegen."
---
1. Lees de klantcontext in AGENTS.md.
2. Kopieer template.py naar pipelines/<bron>.py.
3. Schrijf eerst tests/unit/test_<bron>.py: één unit test per stap.
4. Leg het schema vast als contract in tests/integration/test_contract_<bron>.py.
5. Draai `uv run pytest tests/unit -q` tot alles groen is.
6. Open een PR met 'Closes #<issue>'.
