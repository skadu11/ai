import string
def remove_punctuation(input_string):
    translator = str.maketrans("","",string.punctuation)
    result_string = input_string.translate(translator)
    return result_string
input_string = "hello,world!this is an example of punctuation"
result = remove_punctuation(input_string)
print("original string:")
print(input_string)
print("\nString after removing punctuations:")
print(result)
