from listing_pub.models import Product


class VintedPortalAdapter:
    portal_name = "vinted"

    def prepare_publication_steps(self, product: Product) -> tuple[str, ...]:
        return (
            "Otworz portal Vinted",
            "Zaloguj uzytkownika",
            "Przejdz do formularza dodawania ogloszenia",
            "Dodaj zdjecia",
            f"Wpisz tytul: {product.title}",
            "Wpisz opis produktu",
            "Wybierz kategorie",
            "Wybierz marke",
            "Wybierz rozmiar",
            "Wybierz stan",
            "Wybierz kolor",
            # "Wybierz material",
            "Ustaw cene",
            "Wybierz rozmiar przesylki",
            "Kliknij Dodaj",
        )