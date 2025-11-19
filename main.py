#1
matn=input("Matn kiriting: ")
for qol in range(1,9,1):
    if qol in matn:
        son1=qol
uzunlik=len(son1)
list1=["a","b","c","d","e","f","g","h","r","j","k","l","m","n","o","p","w","x","y","z"]
for qol1 in list1:
    if qol1 in matn:
        harf=qol1
uzunlik1=len(harf)
jami2=len(matn)
probel=jami2-(uzunlik+uzunlik1)
print(f"harflar: {harf}, sonlar: {son1}, probellar: {probel}")

# #2
# son=int(input("son kiriting: "))
# for i in range(1,son,1):
#     if i % 2 == 0:
#         juft=i
#         jami=sum(juft)
#         print(jami)
#     elif i % 2 == 1:
#         toq=i
#         jami1=sum(toq)
#         print(jami1)
#3
# import random 
# random1=random.choice("a","b","c","d","e","f","g","h","r","j","k","l","m","n","o","p","w","x","y","z")
# harf=input("Bir harf kiriting: ")
# if random1==harf:
#     print("Barakalla 1ta urinishda topdingiz")
# else:
#     harf=input("Bir harf kiriting: ")
#     if random1==harf:
#         print("Barakalla 2 ta urinishda topdingiz")
#     else:
#         harf=input("Bir harf kiriting: ")
#         if random1==harf:
#             print("Barakalla 3ta urinishda topdingiz")
#         else:
#             harf=input("Bir harf kiriting: ")
#             if random1==harf:
#                 print("Barakalla 4ta urinishda topdingiz")
#             else:
#                 harf=input("Bir harf kiriting: ")
#                 if random1==harf:
#                     print("Barakalla 5ta urinishda topdingiz")
#                 else:
#                     print("Topa olmadingiz")




