sen = input("Enter a sentence: ")
vowels = "aeiouAEIOU"
vowel = 0

for ch in sen:
    if ch in vowels:
        vowel += 1

print("Number of vowels:", vowel)

revsen = sen[::-1]
if sen == revsen:
    print("The sentence is a palindrome")
else:
    print("The sentence is not a palindrome")