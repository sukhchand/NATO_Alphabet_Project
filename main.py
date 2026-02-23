import pandas as pd


df = pd.read_csv('nato_phonetic_alphabet.csv')
phonetic_dict = {row.letter: row.code for (index, row) in df.iterrows()}

is_on = True
while is_on:
    user_answer = input('Enter a word: ')
    if user_answer.lower() == "exit":
        is_on = False
    else:
        result = [phonetic_dict[letter.upper()] for letter in user_answer]
        print(result)