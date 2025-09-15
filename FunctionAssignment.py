def circleArea(pi, radius):
    return pi * (radius ** 2)
PI = 3.1416
radius = float(input("Radius of the circle: "))
area = circleArea(PI, radius)
print(f"Area of the circle: {area:.2f}")


def totalDue(money, tax_rate):
    return money + (money * tax_rate)
money = float(input("Amount of money: "))
tax_input = input("Tax rate: ")
tax_rate = float(tax_input.strip('%')) / 100
total = totalDue(money, tax_rate)
print(f"Total due: {total:.2f}")


def fahrenheitCelsius(fahrenheit):
    return (fahrenheit - 32) * (5 / 9)
fahrenheit = float(input("Temperature in Fahrenheit: "))
celsius = fahrenheitCelsius(fahrenheit)
print(f"Temperature in Celsius: {celsius:.5f}")


