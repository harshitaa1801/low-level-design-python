### 🧬 Prototype Pattern
The Prototype Pattern is a creational design pattern used to clone objects, especially when object creation is expensive or complex. Instead of creating new instances from scratch, it allows you to copy pre-configured prototypes.


### ❓ What Problem Does the Prototype Pattern Solve?
Creating objects with complex configurations, deep nested structures, or performance-heavy initializations can be inefficient if done repeatedly. Additionally, when many similar objects need to be created with small variations, writing constructors or builders for each variation becomes error-prone and redundant.


## The Prototype Pattern solves this by:

- Allowing you to clone existing, pre-built objects instead of rebuilding them.

- Supporting object templates that can be reused and customized.

- Avoiding subclassing for every possible configuration.

- Supporting run-time object creation (unlike class-based instantiation which is compile-time/static).


### 🧠 Benefits
✅ Faster object creation (no costly re-initialization)

✅ Decouples instantiation from class logic

✅ Cloning allows flexible reuse of configured templates

✅ Ideal for situations involving configuration or deep object graphs


### 📦 Structure
Prototype Interface: Defines the clone() method.

Concrete Prototypes: Implement the actual cloning logic.

Prototype Registry: Stores predefined instances for reuse.

Client: Fetches and customizes clones for use.


### When to Use the Prototype Pattern
- When object creation is expensive or slow.

- When many objects share the same structure but differ in configuration.

- When working with complex or nested objects (deep cloning).

- When avoiding subclass explosion or constructor overloads.


### 🧰 Real-World Use Cases
- Email or Notification templating systems

- UI components with similar layouts

- Game development (copying enemies, characters, weapons)

- Report/document generators with varying dynamic content