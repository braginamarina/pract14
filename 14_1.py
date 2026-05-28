class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type


class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type, flavors):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = flavors

    def show_flavors(self):
        print("Сорта мороженого:")

        for flavor in self.flavors:
            print(flavor)


ice_cream_shop = IceCreamStand(
    "Мороженко",
    "Десерты",
    ["Шоколадное", "Клубничное", "Ванильное"]
)

ice_cream_shop.show_flavors()








