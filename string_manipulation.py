sentence = input("Enter a sentence: ")
sentence = sentence.strip()  # Remove leading and trailing whitespace
sentence = sentence.upper()  # Convert to uppercase
print("Uppercase sentence:", sentence)
sentence = sentence[::-1]  # Reverse the string
print("Reversed sentence:", sentence)
# counts and displays the number of vowels in the sentence regardless of case   
vowels = "AEIOU"
vowel_count = sum(1 for char in sentence if char in vowels)
print("Number of vowels in the sentence:", vowel_count)

"""Ouput
Enter a sentence: The quick brown fox jumped over the lazy dog
Uppercase sentence: THE QUICK BROWN FOX JUMPED OVER THE LAZY DOG
Reversed sentence: GOD YZAL EHT REVO DEPMUJ XOF NWORB KCIUQ EHT
Number of vowels in the sentence: 12
"""