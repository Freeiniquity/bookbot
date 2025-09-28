import sys
type(sys.argv)
sys.argv

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) != 2:
         print("Usage: python3 main.py <path_to_book>")
         sys.exit(1)
    else: path = sys.argv[1]
    text = get_book_text(path)
    number = num_words(text)
    character = char_cnt(text)
    srt = sort_dic(character)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {number} total words")
    print("--------- Character Count -------")
    for char in srt:
        if char["char"].isalpha() == True:
                print(f'{char["char"]}: {char["num"]}')
    print("============= END ===============")
    
from stats import num_words
from stats import sort_dic
from stats import char_cnt
from stats import sort_on

if __name__ == "__main__":
    main()

