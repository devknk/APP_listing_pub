from listing_pub.portals.base import PortalAdapter
from listing_pub.portals.olx import OlxPortalAdapter
from listing_pub.portals.vinted import VintedPortalAdapter


_PORTAL_ADAPTERS: dict[str, PortalAdapter] = {
    OlxPortalAdapter.portal_name: OlxPortalAdapter(),
    VintedPortalAdapter.portal_name: VintedPortalAdapter(),
}


def get_portal_adapter(portal_name: str) -> PortalAdapter:
    try:
        return _PORTAL_ADAPTERS[portal_name]
    except KeyError as exc:
        raise ValueError(f"Nieobslugiwany portal: {portal_name}") from exc
