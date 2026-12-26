full_name = "LUKA GURGENIDZE"

# functions
# print()
# type()
# range()
# len()

# methods:
# .append() - სიაში ამატებს ელემენტს

# .lower() - აპატარევებს სიმბოლებს
# .upper() - ადიდებს სიმლოებს
# .capitalize()

# print("Luka".lower()) # LUKA -> luka | lower აპატარებს 
# print("luka".upper()) # luka -> LUKA | upper ადიდებს
# print("lUka GurGENidZE".capitalize())  

# print(len("luka")) # 4

# sentence = "Happy new year to everyone!!"

# find - პოვნა, ძებნა

# print(sentence.find())

def manual_find(text, char):
    found = False
    for index in range(len(text)):
        if text[index] == char:
            print(index)
            found = True
    if found == False:
        print(-1)

manual_find("luka", "k")