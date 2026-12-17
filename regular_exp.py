import re

# text="Call contact number is 9356719185"
# result=re.findall(r'\d+',text)
# print(result)


# text="Python is Powerful"
# print(re.findall("Python",text))
# print(re.findall("Power",text))


#understandind repetaions
# text="a aa aaa aaaa b ab abb"

# print(re.findall(r'a*',text))#matches zero or more ocurance
# print(re.findall(r'a+',text))#matches one or more occurance
# print(re.findall(r'a?',text))#matches zero or no occurance


## char class
# text="Python123 Java456 C++"

# print(re.findall(r'[A-Z]',text))
# print(re.findall(r'[0-9]',text))
# print(re.findall(r'[A-Za-z]+',text))

#grouping and alteration
# text="I like Python and Java"
# pattern=r"Python|Java|I"
# print(re.findall(pattern,text))


text = "2025-12-16"
pattern = r"(\d{4})-(\d{2})-(\d{2})"
result = re.search(pattern, text)

if result:
    print(result.group(0))  # Output: 2025-12-16 (Full match)
    print(result.group(1))  # Output: 2025       (Group 1: Year)
    print(result.group(2))  # Output: 12         (Group 2: Month)
    print(result.group(3))  # Output: 16         (Group 3: Day)

