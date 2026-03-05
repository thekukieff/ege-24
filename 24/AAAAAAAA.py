from string import ascii_uppercase,digits

def Convert_to(num, base):
    temp = ""
    alphabet = digits+ascii_uppercase
    while num>0:
        temp=alphabet[num%base]+temp
        num//=base
    return temp


# f = open("24-230.txt").read().replace("ZZ","*")
#
# maxl = 0
# arr = f.split("*")
# for x in arr:
#     if x.isdigit():
#         if x[0] == "8" and x[4] == "5" and x[5] == "4" and x[-2:] == "22" and len(x) == len("8???54???22"):
#             maxl = max(maxl,int(x))
# print(maxl)
#
# print(9*9*9*5*7*3)
#
#
# f = open("24-295.txt").read().replace("DE","D*E")
# k = 0
# c = list(map(len,f.split("*")))
# print("qwe"[-2:])
# temp = 0
# arr = []
# for x in c:
#     n = 0
#     if k > len(c)-241:
#         print(c[:-(len(c)-k)])
#         arr.append(sum(c[-(len(c)-k):]))
#         break
#     for y in range(k,241+k):
#         n+=1
#         temp+=c[y]
#         if n==241:
#             arr.append(temp)
#             temp = 0
#             break
#
#
#     k+=1
#
#
#
# print(max(arr))
#

# f = open("24-347.txt").read()
# c = f
# temp = ""
# for x in 'CDEFGHIJKLMNOPQRSTUVWXYZ':
#     c = c.replace(x,"*")
# arr = c.split("*")
# print(arr)
# maxl = 0
# for x in arr:
#     if x != "":
#         if int(x,12)%3 == 0:
#             maxl = max(int(x,12),maxl)
# res = Convert_to(maxl,12)
# print(f.index(res))

# f = open("24-247.txt").readlines()
# a = 1
# for st in f:
#     for x in ascii_uppercase:
#         while x*a in st:
#             a+=1
#
# a -= 1
# arr = []
#
# for l in f:
#     for x in ascii_uppercase:
#         if x*a in l:
#             arr.append(l.count(x))
# print(min(arr))





