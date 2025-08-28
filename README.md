
📝 Python OOP Assignment

This project contains my solutions for practicing Object-Oriented Programming (OOP) in Python.
The assignment has two parts:

Assignment 1 → Design my own class with attributes, methods, constructors, inheritance, encapsulation, and polymorphism.

Activity 2 → Create classes that all have the same action (move()), but each one works differently (polymorphism).

📌 Assignment 1: Design Your Own Class
What the question asked:

Create a class representing anything (like a smartphone, book, or superhero).

Add attributes (characteristics) and methods (things it can do).

Use a constructor (__init__) to give each object its own values.

Show inheritance (one class extending another).

Show polymorphism or encapsulation.

What I did:

I created a base class called Device.

Then I made a Smartphone class that inherits from Device.

It has attributes like storage, apps, owner, and a private battery (__battery) to show encapsulation.

It has methods like install_app() and charge().

I also made a GamingPhone class that inherits from Smartphone.

It overrides the install_app() method to behave differently (this is polymorphism).

Example Output:
Apple iPhone 16 is now ON.
Installed WhatsApp. Remaining storage: 254 GB.
Device: Apple iPhone 16 — On
Owner: Nomize, Battery: 95%, Storage: 254GB, Apps: WhatsApp
------
ASUS ROG Phone 6 is now ON.
Installing heavy game Call of Duty with extra cooling...
Installed Call of Duty. Remaining storage: 123 GB.
ASUS ROG Phone 6 charged to 90%.
Device: ASUS ROG Phone 6 — On
Owner: John, Battery: 90%, Storage: 123GB, Apps: Call of Duty
Cooling System: Vapor Chamber

📌 Activity 2: Polymorphism Challenge
What the question asked:

Create animals or vehicles that share the same action (like move()), but make them behave differently.

What I did:

I made a base class called Vehicle with a method move().

Then I created three child classes:

Car → says "Driving 🚗"

Plane → says "Flying ✈️"

Boat → says "Sailing ⛵"

When I looped through them, each one gave a different output, even though they all used the same method name (move()).

Example Output:
Toyota is driving 🚗
Boeing 737 is flying ✈️
Sea Breeze is sailing ⛵

🚀 How to Run the Code

Open a terminal in the project folder.

Run the files:

python assignment1.py
python activity2.py

🎯 What I Learned

How to create my own classes in Python.

How to use constructors to give objects unique values.

How inheritance allows one class to extend another.

How encapsulation protects private data inside a class.

How polymorphism allows the same method name to behave differently depending on the object.

✨ This assignment helped me understand the basics of OOP in Python in a practical way.
