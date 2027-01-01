#Exercise 1 — Basic string information
"""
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

"""

#Exercise 7 — Split and join

skills = "Python,SQL,Machine Learning,Deep Learning"
skills_list = skills.split(",")
print(f"List: {skills_list}")
joined_skills = " | ".join(skills_list)
print(f"Joined: {joined_skills}")


