def is_long(word):
    return len(word)>5

def filter_words(callback,words):
    result =[]
    for word in words:
        if callback(word):
            result.append(word)
    return result

words=["apple","banana","kiwi","watermelon","mango"]
print("Word with more than 5 charcters : ",filter_words(is_long,words))