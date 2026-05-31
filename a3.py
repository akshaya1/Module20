translator = {
    "Hello": "Hola",
    "Thank You": "Gracias",
    "Goodbye": "Adios"
}

word = input("Enter English word: ")

if word in translator:
    print("Translation:", translator[word])
else:
    print("Word not found")