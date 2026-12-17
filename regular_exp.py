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
text="Python123 Java456 C++"

print(re.findall(r'[A-Z]',text))
print(re.findall(r'[0-9]',text))
print(re.findall(r'[A-Za-z]+',text))
