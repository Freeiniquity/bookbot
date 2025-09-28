def num_words(text):
    words = text.split()
    total = len(words)
    return total

def char_cnt(text):
    count = {}
    words = text.lower()
    for letter in words:
        if letter not in count:
            count[letter] = 0
        count[letter] +=1
    return count
    

def sort_on(items):
    return items["num"]

def sort_dic(words):
    sorted_list = []
    for key, value in words.items():
        new_dict = {"char": key, "num": value}
        sorted_list.append(new_dict)
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list
    
