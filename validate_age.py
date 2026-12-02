def validate_age(age):
	"""Raise ValueError if age is outside the inclusive range 0–120."""
	if not 0 <= age <= 120:
		raise ValueError("Age must be between 0 and 120, inclusive.")


if __name__ == "__main__":
	try:
		entered_age = int(input("Enter your age: "))
		validate_age(entered_age)
	except ValueError as error:
		print(error)
	else:
		print("Age accepted.")

"""Output
Enter your age: 25
Age accepted.

Enter your age: 65
Age accepted.

Enter your age: 121
Age must be between 0 and 120, inclusive.       """ 