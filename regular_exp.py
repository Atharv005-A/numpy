import re

text="Call contact number is 9356719185"
result=re.findall(r'\d+',text)
print(result)

