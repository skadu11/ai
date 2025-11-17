Q.1)Write a python program to remove punctuations from the given string?[ 10 Marks ].

import string
def remove_punctuations(input_string):
    translator = str.maketrans('', '', string.punctuation)
    result_string = input_string.translate(translator)
    return result_string
if __name__ == "__main__":
   input_string = "Hello, World! This is an example string with some punctuations!!!"
result = remove_punctuations(input_string)
  print("Original String:", input_string)
    print("String without Punctuations:", result)
