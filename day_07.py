#Exercise 1 — Basic string information
'''
full_name = "Sakshi Singh"

print(f"Full Name:{full_name}")
print(f"First Character: {full_name[0]}")
print(f"Last Character: {full_name[-1]}")
print(f"Length: {len(full_name)}")

#Exercise 2 — String slicing

text = "Artificial Intelligence"
print(f"First 10 character: {text[:11]}")
print(f"Last 5 character: {text[-5:]}")
print(f"Index 2 to 12: {text[2:13]}")
print(f"Reversed string: {text[::-1]}")

#Exercise 3 — Case conversion

sentence = input("Enter a sentence: ")

print(f"Uppercase: {sentence.upper()}")
print(f"Lowercase: {sentence.lower()}")
print(f"Title case: {sentence.title()}")
print(f"Capitalized version: {sentence.capitalize()}")

#Exercise 4 — Remove extra spaces

text = "   I am learning Python   "

cleaned_text = text.strip()

print("Original:", text)
print("Cleaned:", cleaned_text)

#Exercise 5 — Replace words

sentence = "I love Java. Java is powerful."
new_sentence = sentence.replace("Java", "Python")
print(new_sentence)

#Exercise 6 — Count characters

sentence = input("Enter a sentence: ")
count = sentence.lower().count("a")
print("Number of a:", count)



#Exercise 7 — Split and join

skills = "Python,SQL,Machine Learning,Deep Learning"
skills_list = skills.split(",")
print(f"List: {skills_list}")
joined_skills = " | ".join(skills_list)
print(f"Joined: {joined_skills}")


#Exercise 8 — Username validator

username = input("Enter a username: ")
if len(username) < 5 :
    print("Invalid username: Minimum 5 characters required.")

elif not username.isalnum():
    print("Invalid username: Only letters and numbers allowed.")

else:
    print("Valid username!")

#Exercise 9 — Palindrome checker

word = input("Enter a word: ")

word = word.lower()

if word == word[::-1]:
    print("It is a palindrome!")

else:
    print("It is not a palindrome.")

#Exercise 10 — Mini project: Text analyser

paragraph = input("Enter a paragraph: ")

# 1. Total characters
total_characters = len(paragraph)

# 2. Characters excluding spaces
characters_without_spaces = len(paragraph.replace(" ", ""))

## 3. Total words
total_words = len(paragraph.split())

# 4. Number of vowels

vowels = "aeiou"
vowel_count = 0

for char in paragraph.lower():
    if char in vowels:
        vowel_count += 1

# 5. Number of consonants
consonant_count = 0

for char in paragraph.lower():
    if char.isalpha() and char not in vowels:
        consonant_count += 1

# 6. Count letter a
a_count = paragraph.lower().count("a")

# 7. Uppercase
uppercase_text = paragraph.upper()

# 8. Lowercase
lowercase_text = paragraph.lower()

# 9. Reversed paragraph
reversed_text = paragraph[::-1]

# Display results
print("\n----- TEXT ANALYSER RESULTS -----")

print("Total characters:", total_characters)
print("Characters without spaces:", characters_without_spaces)
print("Total words:", total_words)
print("Number of vowels:", vowel_count)
print("Number of consonants:", consonant_count)
print("Number of letter a:", a_count)
print("Uppercase:", uppercase_text)
print("Lowercase:", lowercase_text)
print("Reversed paragraph:", reversed_text)

'''


print("-".join(["A", "B"]))





