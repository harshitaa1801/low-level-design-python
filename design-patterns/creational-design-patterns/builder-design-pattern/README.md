### What is the Builder Pattern?
The Builder Pattern is a creational design pattern that addresses problems related to object creation mechanisms. It is especially useful when constructing complex objects step-by-step with various optional components.


### ❓ What Problem Does the Builder Pattern Solve?
In many real-world applications, especially those involving objects with many optional or configurable parameters, constructors can become overloaded and hard to manage:

```bash
# Anti-pattern: telescoping constructors
User("John", "Doe", "123 Street", None, None, True, "user.png", False)
```
This causes several problems:

❌ Poor readability and usability.
❌ Difficult to understand which value corresponds to which field.
❌ Error-prone when adding or removing parameters.
❌ Complex validation or setup logic gets entangled in __init__.

### ✅ Builder Pattern solves this by:
- Providing a fluent interface to construct objects.
- Allowing step-by-step object creation, including validation at each step if needed.
- Making the code self-documenting through method names like set_crust() or add_topping().
- Supporting multiple representations/configurations of the same object using reusable logic.


### Why Use the Builder Pattern?
Often in software systems, especially when building configurations or composite objects, the number of constructor arguments can get out of hand. Builder Pattern provides:

- Clarity in object creation
- Step-by-step construction
- Immutability of the final object
- Better readability and maintainability


### Components of Builder Pattern
- Product Class: The complex object to be built (e.g., BurgerMeal)
- Builder Class: Contains methods to set individual properties and a build() method to return the final product
- Director (Optional): Handles the order in which steps are executed


### Benefits of Builder Pattern
- Improves code clarity and reusability
- Separates construction from representation
- Supports chaining of methods
- Promotes immutability if the product class is made final

### 📌 When to Use
- When the object creation involves many parameters (some optional).
- When object creation logic is complex or involves multiple steps.
- When you want to reuse construction logic for different configurations.

### 🧰 Real-World Use Cases
- Building a SQL query or API request object.
- Generating configuration files.
- Assembling complex UI components.
- Constructing immutable objects with flexible options.