class Pizza:
    def __init__(self, size, cheese=False, pepperoni=False, mushrooms=False, onions=False, bacon=False):
        self.size = size
        self.cheese = cheese
        self.pepperoni = pepperoni
        self.mushrooms = mushrooms
        self.onions = onions
        self.bacon = bacon

    def __repr__(self):
        toppings = []
        if self.cheese: toppings.append("cheese")
        if self.pepperoni: toppings.append("pepperoni")
        if self.mushrooms: toppings.append("mushrooms")
        if self.onions: toppings.append("onions")
        if self.bacon: toppings.append("bacon")
        tops = ", ".join(toppings) if toppings else "no toppings"
        return f"Pizza(size={self.size}, toppings={tops})"


class PizzaBuilder:
    def __init__(self):
        self._size = None
        self._cheese = False
        self._pepperoni = False
        self._mushrooms = False
        self._onions = False
        self._bacon = False

    def set_size(self, size):
        self._size = size
        return self

    def add_cheese(self):
        self._cheese = True
        return self

    def add_pepperoni(self):
        self._pepperoni = True
        return self

    def add_mushrooms(self):
        self._mushrooms = True
        return self

    def add_onions(self):
        self._onions = True
        return self

    def add_bacon(self):
        self._bacon = True
        return self

    def build(self):
        if self._size is None:
            raise ValueError("Size must be set before building a pizza")
        return Pizza(
            size=self._size,
            cheese=self._cheese,
            pepperoni=self._pepperoni,
            mushrooms=self._mushrooms,
            onions=self._onions,
            bacon=self._bacon
        )


class PizzaDirector:
    def __init__(self, builder_obj: PizzaBuilder):
        self.builder = builder_obj

    def make_pizza(self, size, cheese=False, pepperoni=False, mushrooms=False, onions=False, bacon=False):
        b = self.builder
        b.set_size(size)
        if cheese: b.add_cheese()
        if pepperoni: b.add_pepperoni()
        if mushrooms: b.add_mushrooms()
        if onions: b.add_onions()
        if bacon: b.add_bacon()
        return b.build()


builder_instance = PizzaBuilder()
director = PizzaDirector(builder_instance)


# Сборка пиццы через директора
pizza = director.make_pizza(size="M", cheese=True, pepperoni=True, bacon=True)
print(pizza)  # Pizza(size=M, toppings=cheese, pepperoni, bacon)