#1.24

def countVow(string):
    count = 0
    for letter in string:
        if letter.lower() in ["a","e","i","o","u"]:
            count += 1
    return count

print(countVow("The Alphabet"))