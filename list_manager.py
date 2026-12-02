numbers = []

while True:
	print("\nList Manager")
	print("a. Add a number")
	print("b. Remove a number by index")
	print("c. Display the list")
	print("d. Quit")

	choice = input("Choose an option: ").strip().lower()

	if choice == "a":
		try:
			number = int(input("Enter an integer to add: "))
			numbers.append(number)
			print(f"Added {number}.")
		except ValueError:
			print("Error: please enter a valid integer.")
	elif choice == "b":
		try:
			index = int(input("Enter the index to remove: "))
			removed = numbers.pop(index)
			print(f"Removed {removed}.")
		except ValueError:
			print("Error: please enter a valid integer index.")
		except IndexError:
			print("Error: the index is out of range.")
	elif choice == "c":
		print("Current list:", numbers)
	elif choice == "d":
		print("Goodbye.")
		break
	else:
		print("Error: choose a, b, c, or d.")

"""Output
List Manager
a. Add a number
b. Remove a number by index
c. Display the list
d. Quit
Choose an option: a
Enter an integer to add: 32
Added 32.

List Manager
a. Add a number
b. Remove a number by index
c. Display the list
d. Quit
Choose an option: a
Enter an integer to add: 25
Added 25.

List Manager
a. Add a number
b. Remove a number by index
c. Display the list
d. Quit
Choose an option: a
Enter an integer to add: 96
Added 96.

List Manager
a. Add a number
b. Remove a number by index
c. Display the list
d. Quit
Choose an option: c
Current list: [32, 25, 96]

List Manager
a. Add a number
b. Remove a number by index
c. Display the list
d. Quit
Choose an option: b
Enter the index to remove: 2
Removed 96.

List Manager
a. Add a number
b. Remove a number by index
c. Display the list
d. Quit
Choose an option: c
Current list: [32, 25]

List Manager
a. Add a number
b. Remove a number by index
c. Display the list
d. Quit
Choose an option: d
Goodbye.
PS C:\cax_231> """