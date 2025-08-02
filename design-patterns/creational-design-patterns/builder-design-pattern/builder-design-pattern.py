'''
The Builder Pattern is a creational design pattern that separates the construction of a complex object from its representation, allowing the same construction process to create different representations.

It's especially useful when:

You have a complex object with many optional parts.

You want to avoid telescoping constructors (many __init__ params).

🏗️ Builder Pattern in Python — Example
Let’s implement a PizzaBuilder to construct different types of pizzas.
'''


# ✅ Step 1: The Product
class Pizza:
    def __init__(self):
        self.crust = None
        self.sauce = None
        self.toppings = []

    def __str__(self):
        return f"Pizza with {self.crust} crust, {self.sauce} sauce, and toppings: {', '.join(self.toppings)}"

# ✅ Step 2: The Builder
class PizzaBuilder:
    def __init__(self):
        self.pizza = Pizza()

    def set_crust(self, crust_type):
        self.pizza.crust = crust_type
        return self

    def set_sauce(self, sauce_type):
        self.pizza.sauce = sauce_type
        return self

    def add_topping(self, topping):
        self.pizza.toppings.append(topping)
        return self

    def build(self):
        return self.pizza


# ✅ Step 3: The Director (Optional but helpful)
class PizzaDirector:
    def __init__(self, builder: PizzaBuilder):
        self.builder = builder

    def make_margherita(self):
        return (self.builder
                .set_crust("thin")
                .set_sauce("tomato")
                .add_topping("mozzarella")
                .add_topping("basil")
                .build())

    def make_pepperoni(self):
        return (self.builder
                .set_crust("thick")
                .set_sauce("barbecue")
                .add_topping("pepperoni")
                .add_topping("cheese")
                .build())


# ✅ Step 4: Usage
# Build manually
custom_pizza = (PizzaBuilder()
                .set_crust("cheese burst")
                .set_sauce("pesto")
                .add_topping("olives")
                .add_topping("onions")
                .build())

print(custom_pizza)
# Output: Pizza with cheese burst crust, pesto sauce, and toppings: olives, onions

# Build using Director
director = PizzaDirector(PizzaBuilder())
pepperoni = director.make_pepperoni()
print(pepperoni)
# Output: Pizza with thick crust, barbecue sauce, and toppings: pepperoni, cheese

'''
🧠 Key Points:
Fluent interface: Methods return self for chaining.

Flexible: You can choose what parts to include.

Separation of concerns: Building logic is separated from representation (Pizza) and orchestration (PizzaDirector).
'''