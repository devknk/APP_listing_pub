from listing_pub.models import Product


class OlxPortalAdapter:
    portal_name = "olx"

    def prepare_publication_steps(self, product: Product) -> tuple[str, ...]:
        return (
            "Otworz portal OLX",
            "Zaloguj uzytkownika",
            "Przejdz do formularza dodawania ogloszenia",
            f"Wpisz tytul: {product.title} [min. 16 znakow]",
            "Wcisnij Dalej",
            "Wcisnij dodaj zdjecia",
            "Wybierz zdjecia",
            "Wcisnij upload",
            "Wybierz stan",
            "Wybierz marke",
            "Wybierz kolor",
            "Wpisz cene",
            "Wpisz opis produktu",
            "Wlacz autoprzedluzenie",
            "Wpisz lokalizacje",
            "Usun numer telefonu",
            "Kliknij publikuj",
        )
