#input() always returns a string because it is designed to read raw text from the keyboard

num = int(input("Enter a number: "))
print(num, type(num))  # e.g., 10 <class 'int'>

price = float(input("Enter a price: "))
print(price, type(price))  # e.g., 15.5 <class 'float'>

