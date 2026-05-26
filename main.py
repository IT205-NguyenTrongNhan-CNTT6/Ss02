# n = int(input("Nhập vào 1 số từ 2 đến 8 :"))
# match n :
#   case 2: 
#    print("Monday") 
#   case 3: 
#    print("Tuesday") 
#   case 4 : 
#    print("Wednesday")
#   case 5 : 
#    print("Thursday")
#   case 6 : 
#    print("Friday")
#   case 7:
#    print("Saturday")
#   case 8 : 
#    print("Sunday")
#   case _: 
#    print("Lỗi")
 
# for i in range(1,9):
#     print ("Con cặt",end = " bú ") 

# i = 2
# while ( i <= 10 ):    
#     if i == 4 : 
#         i +=  2
#         continue
#     print(i)
#     i += 2


# while True:
#  n = int(input("Nhập 1 số : "))
#  if n > 0 : 
#   print(f"Số nguyên dương là {n}")
#   break
# print("Không phải số nguyên dương,Nhập lại : ")
  
  
# n = -1
# while (n < 0) : 
#   n = int(input("Nhập 1 số : ")) 
 
# print (f"Số dương là {n}")

# a = 6
# b = 3

# for i in range (1,b,1) : 
#   if a % i == 0 and b % i == 0 :  
#     print (f"Số ucln cho cả 2 là : {i}")
#     break

# a = 9 ; b = 12 
# if a > b : 
#     max = a 
# else : 
#     max = b 
# for i in range (max,9 * 12 ,1) :
#   if (i % a == 0 and i % b == 0 ) :
#      print (f"BCLN là : {i}")
#      break
     
# 2*a+ b = 10 
# b = 10 - a^2 
# a =(10 - b) / a

# for i in range(1,11,1):
#   a  = (10 - i) / 2 
#   if (a % ((10 - i ) // 2) == 0 ) :
#      print (f"A = {a} - B = {i}")

for i in range(1,11,1):
  a  = (10 - i) / 2 
  if (a == int(a) ) :
     print (f"A = {a} - B = {i}")