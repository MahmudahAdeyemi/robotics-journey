def word_count(text):
    words = text.lower().split()
    mydic = {}
    for word in words:
        mydic[word]= mydic.get(word,0)+1
    return mydic
print(word_count("The robot saw the ROBOT"))