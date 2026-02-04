class ClothingItem:
    def __init__(self, item_id, name, brand, color):
        self.id = item_id
        self.name = name
        self.brand = brand
        self.color = color
        self.is_clean = True

    def mark_as_dirty(self):
        self.is_clean = False

    def mark_as_clean(self):
        self.is_clean = True


class Top(ClothingItem):
    def __init__(self, item_id, name, brand, color, sleeve_length):
        super().__init__(item_id, name, brand, color)
        self.sleeve_length = sleeve_length

top1 = Top(1, "Tshirt", "Nike","Black","Short")
top2 = Top(2, "Shirt", "Polo","Black","Long")
top3 = Top(1, "Sweater", "H&M","Sky blue","Full")

top1.mark_as_dirty()

print(top1.name, top1.brand, top1.color, top1.sleeve_length, top1.is_clean)
print(top2.name, top2.brand, top2.color, top2.sleeve_length, top2.is_clean)
print(top3.name, top3.brand, top3.color, top3.sleeve_length, top3.is_clean)