#1.36

def countWords(string):
    Words = []
    Amount = []
    temp = ""
    for char in string:
        #Store words in temp, if a space follows, count it as a word and check current word list
        if char == ' ':
            if temp in Words:
                for i in range(len(Words)):
                    if Words[i] == temp:
                        Amount[i] += 1
                        temp = ""
                        break
            else:
                Words.append(temp)
                Amount.append(1)
                temp = ""
        else:
            temp += char
    return Words + Amount


print(countWords("I am am words "))

