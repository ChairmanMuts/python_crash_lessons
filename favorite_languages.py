favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
    'michael': 'java',
    'lisa': 'c++',
    'john': 'javascript',
    'susan': 'python',
    'david': 'c#',
    'linda': 'ruby',
    'james': 'python',
    'mary': 'c',
}
print("\tThe favorite languages of my friends are:")
for name, language in favorite_languages.items():
    print(f"\t{name.title()}: {language.title()}.")

print("\n\tThe following languages have been mentioned:")
for language in sorted(set(favorite_languages.values())):
    print(f"\t{language.title()}")
print('\n')

friends = ['phil', 'susan', 'michael']
print("\tThe following friends have taken the poll:")
for name in sorted(favorite_languages.keys()):
    if name in friends:
        language = favorite_languages[name].title()
        print(f"\t{name.title()}, I see your favorite language is {language}!")

print("\n\tThe following people have taken the poll:")
for name in sorted(favorite_languages.keys()):
    print(f"\t{name.title()}")

print("\n\tThe following people have not taken the poll:")
poll_candidates = ['jackson', 'richards', 'henry', 'lisa', 'john', 'susan', 'david', 'linda', 'james', 'mary', 'michael', 'sarah', 'edward', 'phil', 'jen']
for name in sorted(poll_candidates):
    if name not in favorite_languages.keys():
        print(f"\t{name.title()}, please take the poll!")
    elif name in friends:
        print(f"\t{name.title()} my friend, thank you for taking the poll!")
    elif name in favorite_languages.keys():
        print(f"\t{name.title()}, thank you for taking the poll!")
