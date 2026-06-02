balance=30000
pin=5555
at=3
print("BANK AL-JAWAD".center(50))
while True:
   
    
    while at>0:
        p=int(input("Enter your pin:"))
        if p==pin:
            c=int(input("PRESS 1 FOR DEPOSITE               PRESS 2 FOR WITHDRAW\n        \nPRESS 3 FOR BALANCE INQUARY         PRESS 4 FOR EXIST:"))
            if c==1:
                am=int(input("Enter your amount:"))
                balance+=am
                print(f"You have deposited {am} and your current balance is rupess {balance}")
            elif c==2:
                w=["A.500      B.5000\nC.10000     D.Other amounts:"]
                for a in w:
                    am=str(input(a))
                    if am=="a" or am=="1":
                        balance-=500
                        print(f"You have withdrawl {500} and your current balance is rupess {balance}")
                    elif am=="b" or am=="2":
                        balance-=5000
                        print(f"You have withdrawl {5000} and your current balance is rupess {balance}")
                    elif am=="c" or am=="3":
                        balance-=10000
                        print(f"You have withdrawl {10000} and your current balance is rupess {balance}")
                    elif am=="d" or am=="4":
                        ad=int(input("Enter the amount:"))
                        if ad>balance:
                            print("insufficent balance!")
                        elif ad>20000:
                             print("please enter amount in the multiples of 500")
                        else:
                            balance-=ad
                            print(f"You have withdrawl {ad} and your current balance is rupess {balance}")
            elif c==3:
                print(f"your current balance is rupees {balance}")
            else:
                print("Thanks for using ATM")
                break            
        else:
            print("Invalid password, Try again")
            at-=1
            if at==0:
                print("system crashed")
    break
