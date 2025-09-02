text = input("enter a string:")

vowels="aeiouAEIOU"

count=0

for x in text:
    if x in vowels:
        count += 1

print("number of vowels:" , count) 

