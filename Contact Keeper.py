
# bank account in  statments; project using function.
balance=0
def check_balance():
      print("total balance in your account is",balance)
      
def deposit(d_amt):
    global balance
    balance = balance + d_amt
    print(d_amt,"RS.deposit")
    
def withdraw(w_amt):
    global balance
    if w_amt<=balance:
     balance = balance - w_amt
     print(w_amt,"Rs. Withdrawl")
    else:
     print("insuffient balance")

while True:
    ch = int(input("enter a choice \n1.check\n2.deposit\n3.withdraw\n4.exit"))
    print()
    if ch==1:
        check_balance()
    elif ch==2:
        d_amt=int(input("enter a deposit"))
        deposit(d_amt)
    elif ch==3:
        w_amt=int(input("enter a withdraw"))
        withdraw(w_amt)
    elif ch==4:
        print("exiting....")
        break
    else:
        print("Invalid choice...")

'''

 
##x=0 #gobal variable
##def fun1():
##  y=0   # local variable
##  print("logically inside fun1",x)
##  print("logically inside fun2",y)
##  print("logically inside fun3",z)
##def fun2():
##   z=0
##   print("logically inside fun3",x)
##   print("logically inside fun2",y)
##   print("logically inside fun2",z)
##fun1()
##fun2()
##   print("logically inside,outside functiom",x)
##   print("logically inside,outsidefunction",y)
##   print("logically inside,outside function",z)
 

'''


         
  
    

