class ClothingItem:
    def __init__(self, brand: str, color: str):
        self._brand = brand
        self._color = color
        self._is_clean = True


    def mark_as_dirty(self):
        self._is_clean = False

    def wash(self):
        self._is_clean = True

    def get_is_clean(self):
        return self._is_clean


class Top(ClothingItem):
    def __init__(self, brand: str, color: str, sleeve_length: str):
        super().__init__(brand, color)
        self.sleeve_length = sleeve_length


class Bottom(ClothingItem):
    def __init__(self, brand: str, color: str, waist_size: int):
        super().__init__(brand, color)
        self.waist_size = waist_size


class Shoe(ClothingItem):
    def __init__(self, brand: str, color: str, size: float, shoe_type: str, heel_height: int):
        super().__init__(brand, color)
        self.size = size
        self.type = shoe_type
        self.heel_height = heel_height


class Outfit:
    def __init__(self, name: str, top: Top, bottom: Bottom, shoes: Shoe):
        self._name = name
        self._top = top
        self._bottom = bottom
        self._shoes = shoes

    def can_wear(self) -> bool:
        return (self._top.get_is_clean() and
                self._bottom.get_is_clean() and
                self._shoes.get_is_clean())


if __name__ == "__main__":
    my_shirt = Top("Nike", "Blue", "Short")
    my_jeans = Bottom("Levi's", "Black", 32)
    my_sneakers = Shoe("Adidas", "White", 10.5, "Sneaker", 0)

    monday_outfit = Outfit("Monday Power Suit", my_shirt, my_jeans, my_sneakers)

    print(f"Can I wear my outfit? {monday_outfit.can_wear()}")

    my_shirt.mark_as_dirty()
    print(f"Can I wear it after spilling coffee? {monday_outfit.can_wear()}")

    my_shirt.wash()
    print(f"Can I wear it after laundry day? {monday_outfit.can_wear()}")