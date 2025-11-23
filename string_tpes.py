text = "I love Python"

# Split
words = text.split()
print(words)

# Join
joined = " ".join(words)
print(joined)


text = "I love Java"
updated = text.replace("Java", "Python")

print(updated)


text = "I love Python"

print("Python" in text)
print("Java" in text)

text = "banana"

print("Count of 'a':", text.count("a"))


text = "Hello World"

print(text.upper())
print(text.lower())


text = "Python"
print("Reversed:", text[::-1])


text = "Python Programming"

print(text[0:6])      # Python
print(text[7:])       # Programming
print(text[:6])       # Python
print(text[-11:-1])   # Programmmin


text = "Python"

print("First character:", text[0])
print("Last character:", text[-1])


text = "Gauri Deshpande"
print("Length of string:", len(text))


# Basic string example

text = "Hello Python"

print("String:", text)
print("Type:", type(text))
