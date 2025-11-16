#1
matn = input("Matn kiriting: ")
open("fayl.txt", "w").write(matn)
#2
matn = open("fayl.txt", "r").read()   
katta = matn.upper()                  
print(katta)
#3
sa1=open("txt.txt","r")
list1=list(sa1)
print(list1)
#4
sa1=open("txt.txt","r")
for i in sa1:
    if 5<len(i):
        print(i)
#5 tushunmadim
 