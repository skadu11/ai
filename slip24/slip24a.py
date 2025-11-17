Q.1)Write a python program to sort the sentence in alphabetical order?


def sort_sentence_alphabetically(sentence):
    words = sentence.split()
    sorted_words = sorted(words)
    sorted_sentence = ' '.join(sorted_words)
    return sorted_sentence

if __name__ == "__main__":
    input_sentence = input("Enter a sentence: ")
    sorted_sentence = sort_sentence_alphabetically(input_sentence)
    print("Sorted Sentence:", sorted_sentence)

