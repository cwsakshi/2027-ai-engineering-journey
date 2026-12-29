#Exercise 1. Create a list of 5 AI/ML skills. Print the first, last and third elements.

skills = ["Python", "Machine Learning", "Deep Learning", "Data Analysis", "Natural Language Processing"]
print("First skill:", skills[0])
print("Last skill:", skills[-1])
print("Third skill:", skills[2])

#Exercise 2. Create a list of 5 numbers. Calculate their sum, average, maximum and minimum.

numbers = [10, 20, 30, 40, 50]
print("Sum:", sum(numbers))
print("Average:", sum(numbers) / len(numbers))
print("Maximum:",  max(numbers))
print("Minimum:", min(numbers))

#Exercise 3. Create a list of fruits. Add two fruits, remove one and insert another at index 1.

fruits = ["Apple", "Banana", "Cherry", "Date", "Elderberry"]
fruits.extend(["Fig", "Grape"])
fruits.remove("Date")
fruits.insert(1, "Blueberry")
print(fruits)

#Exercise 4. Given a list with duplicate numbers, count how many times a particular number occurs.

numbers = [1, 2, 3, 4, 5, 2, 3, 2, 4, 5]
count = numbers.count(2)
print(f"The number 2 occurs {count} times in the list.")    

#Exercise 5. Create a tuple containing your name, age and college. Unpack it into three variables.

me = ("Sakshi", 21, "VJTI")
name, age, college = me
print(f"My name is {name}, I am {age} years old, and I study at {college}.")

#Exercise 6. Create two sets of student IDs. Find their union, intersection and difference.

set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}
print("Union:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference:", set1 - set2)

#Exercise 7. Given a list of names with duplicates, convert it into a set of unique names.

names = ["Alice", "Bob", "Charlie", "Alice", "Bob"]
unique_names = set(names)
print("Unique names:", unique_names)    


#Exercise 8. Create a dictionary containing a student's name, age, college and CGPA . Print each value.

student = {"name": "Sakshi",
    "age": 21,
    "college": "VJTI",
    "CGPA": 9.5}
for key, value in student.items():
    print(f"{key}: {value}")

#Exercise 9. Add a new subject and update the student's CGPA in your dictionary. Then loop through all key-value pairs.

student["subject"] = "AI/ML"
student["CGPA"] = 9.6
for key, value in student.items():
    print(f"{key}: {value}")    

#Exercise 10. Create a nested dictionary containing 3 students, each with their name and marks. Print the name and marks of each student.

students = {
    "student1": {"name": "Alice", "marks": 85},
    "student2": {"name": "Bob", "marks": 90},
    "student3": {"name": "Charlie", "marks": 95}
}       

for student_id, student_info in students.items():
    print(f"Name: {student_info['name']}, Marks: {student_info['marks']}")

