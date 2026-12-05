# Money Exchange Calculator

while True:
    print("Choose the rate you want to use for the conversion:")
    print("Option 1: 1 US$ = 77 BDT")
    print("Option 2: 1 US$ = 77.5 BDT")
    print("Option 3: Exit")

    option = input("Enter your option (1, 2, or 3): ")

    if option == "1":
        rate = 77
    elif option == "2":
        rate = 77.5
    elif option == "3":
        print("Exiting...")
        break
    else:
        print("Invalid option. Try again.\n")
       

    money = float(input("Enter the amount in US$: "))
    cal_amount = money * rate

    print("The amount in BDT: ", cal_amount, "BDT\n")