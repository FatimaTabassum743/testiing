class NegativeNNumbersNotAllowed(Exception):
    pass
age=int(input("Enter Your Age: "))
if age < 0:
    raise NegativeNNumbersNotAllowed("Negative numbers are not allowed for age.")