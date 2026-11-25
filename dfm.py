word=input("Enter the string : ")

dict_count={}


for ch in word:
     if ch in dict_count:
          dict_count[ch]+=1
     else:
          dict_count[ch]=1

print(dict_count)