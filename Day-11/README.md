# 🐍 Day 11 — Abstraction & Exception Handling
Part of my 150 Days of Python for AI/ML learning journey.
📌 Topics Covered
1. Abstract Classes
- Using ABC and abstractmethod from Python's abc module.
- Creating abstract classes and methods.
- Preventing direct instantiation of an abstract class.
2. Multiple Abstract Methods
- Defining multiple methods in an abstract class.
- Implementing those methods in child classes.
- Example: a basic payment system.
3. Abstraction + Polymorphism
- Using a common abstract interface.
- Implementing the same method differently in different classes.
- Example: Dog and Cat implementing sound() differently.
4. Real-World Abstraction Examples
- Payment systems using:
  - UPI
  - Credit Card
  - Cash
- Shape abstraction using:
  - Circle
  - Rectangle
5. Exception Handling
- try / except
- Handling ValueError
- Handling ZeroDivisionError
- Multiple exception handling
- else
- finally
🧠 Key Learning
Abstraction allows us to define what an object should do without specifying all the implementation details.
Polymorphism allows different classes to provide their own implementation of the same method.
Exception handling makes programs more robust by allowing us to handle runtime errors gracefully instead of crashing unexpectedly.
▶️ How to Run
Make sure Python is installed, then run:
python main.py
or, depending on your system:
python3 main.py
Some examples in this file use input(), so the program will ask for values in the terminal.
📂 Project Structure
Day-11/
├── main.py
└── README.md
⚠️ Note
In the payment example, make sure the class name used when creating the credit-card payment object matches the class that was defined:
credit = CreditCard()
instead of:
credit = CreditCardPayment()
🚀 Learning Journey
Day 11 / 150 Days of Python for AI/ML
Continuing to build strong Python fundamentals before moving deeper into AI and Machine Learning.