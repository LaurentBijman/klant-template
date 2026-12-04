"""Schema-contract voor jouw bron.

TODO(vul in): hernoem naar tests/integration/test_contract_<bron>.py, gelijk aan je pipeline.

Het contract legt vast welke kolommen en types de bron levert. Verandert de bron
of de pipeline, dan faalt deze test en ziet de reviewer dat in de PR.
"""

import pytest

from pipelines import jouw_bron

# Het afgesproken schema, los van de code vastgelegd: kolomnaam -> type.
VERWACHT_SCHEMA = {
    "id": int,
    "naam": str,
}
VERWACHT_VERPLICHT = ("id",)


@pytest.mark.skip(reason="TODO(vul in): leg het schema van jouw bron vast")
def test_schema_contract():
    assert jouw_bron.SCHEMA == VERWACHT_SCHEMA
    assert jouw_bron.VERPLICHT == VERWACHT_VERPLICHT

    # Een voorbeeldrij zoals de bron die echt levert, door de hele keten.
    voorbeeld = "id,naam\n1,Anna\n"
    records = jouw_bron.valideren(jouw_bron.laden(voorbeeld))
    assert list(records[0]) == list(VERWACHT_SCHEMA)
    for kolom, type_ in VERWACHT_SCHEMA.items():
        assert isinstance(records[0][kolom], type_)
