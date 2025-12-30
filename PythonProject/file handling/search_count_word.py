import sys

def search_word(word, string):
    return string.count(word)

if __name__=="__main__":
    filename = sys.argv[1]
    word = sys.argv[2]
    with open(filename) as f:
        string=f.read()
        word = search_word(word, string)
        #print(dir())
        print(f"the word is appeared {word} time in file {filename}")
        
        