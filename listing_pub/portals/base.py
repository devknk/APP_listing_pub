from typing import Protocol

from listing_pub.models import Product


class PortalAdapter(Protocol):
    portal_name: str

    def prepare_publication_steps(self, product: Product) -> tuple[str, ...]:
        """Zwraca kroki potrzebne do przygotowania publikacji."""
