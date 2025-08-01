from cal_fun import do_addition, do_subtraction, do_multiplication, do_division 
def main():
    print("Welcome the cal app")
    """
    select the function options
    1.add
    2.sub
    3.multiply
    4.Division
    """
    input_choice = input("please enter the choice(1 or 2 or 3):")
    a = int(input("enter first num:"))
    b = int(input("enter second num:"))

    if input_choice == '1':
        result = do_addition(a,b)
    elif input_choice == '2':
        result = do_subtraction(a,b)
    elif input_choice == '3':
        result = do_multiplication(a, b)
    elif input_choice == '4':
        result = do_division(a, b)
    else:
        print("invalid choice")

        return
    print(f"the result is:{result}")
if __name__ == "__main__":
    main()

