#Step 1 use of function to print multiplication table
def table(num):
    print("\n" , "=" * 30)
    print(f"  MULTIPLICATION TABLE FOR {num}")
    print("=" * 30)
    
#Step 2 loop from 1 to 20 to print the multiplication table

    for i in range(1, 21):
        result = num * i
        print(f"{num:>2}  x  {i:<2}  =  {result:>3}")

    print("=" * 30)

#Step 3 main loop keeps program running  until exit

while True:
    user_input = input("\nEnter a number (1–20) or 'exit' to quit: ").strip()
    
#Step 4 Condition to see if you want to exit

    if user_input.lower() == "exit":
        print("\nProgram ended. ")
        break
#Step 5 check if input is a number btwn 1-20

    if not user_input.isdigit():
        print(" Please enter a valid number.")
        continue

    number = int(user_input)
#Step 6 Check range 1-20 and print if yes
    if 1 <= number <= 20:
        table(number)
    else:
        print(" Number must be between 1 and 20.")