# Question 1: String Concatenation
string1 = "Hello "
string2 = input("Enter your Name: ")
result = string1 + string2
print(result)

string3 = ", welcome to Python programming"
final = result + string3
print(final)

# Question 2: String Slicing and Indexing
print("First character:", final[0])
print("Last character:", final[-1])
print("First 5 characters:", final[:5])
print("Last 11 characters:", final[-11:])
print("Reversed string:", final[::-1])

start = final.find("Python")
print("Extracted word:", final[start:start + 6])

# Question 3: String Methods
strM = "Python beginner tutorial"

upper = strM.upper()
print("Uppercase:", upper)

lower = upper.lower()
print("Lowercase:", lower)

print("Capitalized:", lower.capitalize())
print("Count of 't':", strM.count("t"))
print("Replaced:", strM.replace("Python", "Machine Learning"))

# Tuples: Creation, Modification and Access
t1 = (10, 20, 30)
t2 = (40, 50, 60)

t_combine = t1 + t2
print("Combined tuple:", t_combine)
print("Repeated 3 times:", t_combine * 3)
print("3rd element:", t_combine[2])
print("First three elements:", t_combine[:3])
print("Last three elements:", t_combine[-3:])