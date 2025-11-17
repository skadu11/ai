import string
def remove_punctuation(input_string):
    return input_string.translate(str.maketrans(' ',' ',string.punctuation))
input_str = "Hello, world! This is a test string."
cleaned_str = remove_punctuation(input_str)
print(cleaned_str)
