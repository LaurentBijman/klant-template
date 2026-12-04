"""Unit tests voor pipelines/jouw_bron.py.

TODO(vul in): hernoem naar tests/unit/test_<bron>.py, gelijk aan je pipeline.

Patroon voor elke test:
- Concrete invoer met een verwachte uitkomst die je zelf hebt nagerekend.
- Randgevallen: leeg, null, precies op de grens.
- Geen mocks van onze eigen code. Alleen de buitenwereld (bestanden, netwerk) blijft buiten de test.
"""

import pytest

from pipelines import jouw_bron


def test_module_importeert():
    assert callable(jouw_bron.laden)
    assert callable(jouw_bron.valideren)
    assert callable(jouw_bron.schrijven)


# Ze moeten eerst falen.
# Schrijf de tests voor je eigen bron vóór de code, en zie ze eerst rood worden.
@pytest.mark.skip(reason="TODO(vul in)")
def test_voorbeeld_patroon():
    # Concrete invoer, verwachte uitkomst zelf nagerekend.
    tekst = "id,naam\n1,Anna\n2,\n"
    assert jouw_bron.laden(tekst) == [
        {"id": "1", "naam": "Anna"},
        {"id": "2", "naam": ""},
    ]

    # Randgeval: leeg.
    assert jouw_bron.laden("") == []
    assert jouw_bron.valideren([]) == []

    # Randgeval: null. Lege naam mag (wordt None), leeg id niet.
    assert jouw_bron.valideren([{"id": "2", "naam": ""}]) == [{"id": 2, "naam": None}]
    with pytest.raises(ValueError):
        jouw_bron.valideren([{"id": "", "naam": "Anna"}])

    # Randgeval: precies op de grens. Vervang door de grens van jouw bron,
    # bijvoorbeeld een bedrag van exact 0 of een datum van exact vandaag.
    assert jouw_bron.valideren([{"id": "0", "naam": "Grens"}]) == [{"id": 0, "naam": "Grens"}]

    # Hele keten: wat erin gaat, komt er netjes uit.
    assert jouw_bron.schrijven([{"id": 2, "naam": None}]) == "id,naam\n2,\n"
