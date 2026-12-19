sentence = input("Enter a sentence: ")

letters = set()

for i in sentence.lower():
    if i.isalpha():
        letters.add(i)

if len(letters) == 26:
    print("The sentence is a pangram")
else:
    print("The sentence is not a pangram")
    