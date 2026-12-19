
print("="*60)
print("Welcome to Text Analyzer")
print("="*60)

Text = input("Please enter the text to analyze: ")

characters = len(Text)
print("characters :" , characters)

words = Text.split()
words_count = len(words)
print("words :" , words_count)

sentence = Text.count(".") + Text.count("?") + Text.count("!")
print("sentence :" , sentence)


