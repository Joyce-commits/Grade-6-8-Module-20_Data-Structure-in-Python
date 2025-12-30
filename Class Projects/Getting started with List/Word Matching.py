# Word Matching

def match_word(words):
    character = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            character = character + 1
            lst.append(word)
    print("List of words with first and last character same \n", lst)
    return character

count =['abc', 'cfc', 'xyz', 'aba', '1221']
match_word(count)
print("Number of words having first and last character same : ", match_word(count))


    
    