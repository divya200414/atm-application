while True:
    account=100000
    card="c"
    password=1234
    user=input("Insert card:")
    if user==card:
        print("Welcome Divya")
        user_password=int(input("enter the password:"))
        if user_password==password:
            print("options")
            print("1.Balance")
            print("2.Withdraw")
            print("3.Exit")
            choice=int(input("enter the option:"))
            if choice==1:
                print("Account Balance is:",account)
                print("THANK YOU! HAVE A NICE DAY")
            elif choice==2:
                print("Account Balance is:",account)
                amount=int(input("enter the amount:"))
                if amount>account:
                    print("Insufficient balance")
                else:
                    account-=amount
                    print("Remaining Balance is:",account)
                    print("THANK YOU! HAVE A NICE DAY")
            elif choice==3:
                print("THANK YOU FOR BANKING")
            else:
                print("Invalid option")
        else:
            print("wrong password")
    else:
        print("Invalid card")
    
                
    
