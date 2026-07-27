import pytest

from listing_pub.database import get_db_product, init_db
from listing_pub.portals.registry import get_portal_adapter
from test_services import create_test_product


def test_get_portal_adapter(tmp_path) -> None:
    db_path = tmp_path / "products.sqlite3"
    init_db(db_path)
    product_id = create_test_product(db_path=db_path)
    product = get_db_product(product_id, db_path=db_path)

    olx_adapter = get_portal_adapter("olx")
    steps = olx_adapter.prepare_publication_steps(product)

    assert olx_adapter.portal_name == "olx"
    assert steps
    assert "Otworz portal OLX" in steps

    vinted_adapter = get_portal_adapter("vinted")
    assert vinted_adapter.portal_name == "vinted"
    assert "Otworz portal Vinted" in vinted_adapter.prepare_publication_steps(product)

    with pytest.raises(ValueError):
        get_portal_adapter("unknown")
