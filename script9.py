#replacement of vowels
string = input("Enter a line where you want to replace vowels with '-': ")
vowels = "аеёиоуыэюяАЕЁИОУЫЭЮЯaeiouAEIOU"
result_string = ""
for char in string:
    if char in vowels:
        result_string += "-"
    else:
        result_string += char
print (f"{result_string}")
