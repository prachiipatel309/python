print("Welcome to the Data Analzer and Transformer Program")

global array
array = []
while(True):

    print("\n====================================================")
    print("\nMain Menu:")
    print("1. Input Data")
    print("2. Display Data Summary (Built-in Functions)")
    print("3. Calculate Factorial (Recursion)")
    print("4. Filter Data by Threshold (Lambda Function)")
    print("5. Sort Data")
    print("6. Display Dataset Statistics (Return Multiple values)")
    print("7. Exit Program")

    choice = int(input("Please enter your choice: "))

    match(choice):
        case 1:
            print("\n---- Input Data ----")
            print("\n1. Enter data in 1D array")
            print("2. Enter data in 2D array")

            choice_no = int(input("\nEnter your choice: "))

            array = []

            match(choice_no):
                case 1:
                    userdata = input("\nEnter Data for a 1D array (separated by spaces): ").split(" ")

                    for data in userdata:
                        array.append(int(data))
                    print("Data Stored:",array)
                        
                    print("\nData has been stored successfully!")
                                    

                case 2:
                    print("\nEnter Data for a 2D array")
                    row = int(input("Enter number of rows:"))
                    col = int(input("Enter number of columns:"))

                    for i in range(0,row):
                        temp =[]
                        userdata = input(f"Enter your {col} data (separated by comma) for row {i+1}:").split(",")
                        
                        for data in userdata:
                            temp.append(int(data))
                        array.append(temp)
                    print("Data Stored:",array)
                       
                    print("\nData has been stored successfully!")
               
                case _:
                    print("Please Enter valid choice")

        case 2:
            if len(array) == 0:
                print("No data found.")

            else:
                
                flat = []
                if choice_no == 1:
                   flat = array.copy()

                elif choice_no ==2 :
                    for row in array:
                         flat.extend(row)

                print("\n---- Data Summary ----")
                print("\nTotal Elements:",len(flat))
                print("Minimun value:",min(flat))
                print("Maximum value:",max(flat))
                print("Sum of all Values:",sum(flat))
                def avg(flat): 
                    avg =sum(flat)/len(flat)
                    print("Average Value:",avg)
                    return avg
                avg(flat)

        case 3:
            print("\n---- Calculate Factorial ----")
            
            n= int(input("\nEnter a number to calculate its factorial: "))
            if n <0 or n==0 or n==1:
                print("Factorial is not possible")
            else:
                def factorial(n):
                    fact = 1
                    for i in range(1,n+1):
                        fact = fact*i
                    print("Factorial of",n,"is:",fact)
                    return fact

                factorial (n)

        case 4:
            print("\n---- Filter Data ----")

            if len(array) == 0:
                print("No data found.")
            
            else:
                flat = []

                if choice_no == 1:
                    flat = array.copy()

                elif choice_no == 2:
                    for row in array:
                        flat.extend(row)

                user_value = int(input("Enter a threshold value to filter out data above this value:"))
                data_list = list(filter(lambda x: x >= user_value, flat))

                print(f"\nFiltered data:(value >= {user_value}):","\n",data_list)

        case 5:
            print("\n---- Sort Data ----")
            if len(array) == 0:
                print("No data found.")

            else:
                print("\nChoose sorting option:")
                print("1. Ascending")
                print("2. Descending")

                option = int(input("Enter Your Choice: "))

                flat = []
                if choice_no == 1:
                    flat = array.copy()
                
                elif choice_no == 2:
                    for row in array:
                        flat.extend(row)


                match(option):
                
                    case 1:
                        print("\nSorted Data in Ascending Order:")
                        flat.sort()  
                        print(flat)

                    case 2:              
                        print("\nSorted Data in Descending Order:")
                        flat.sort(reverse=True)  
                        print(flat)

                        
                    case _:
                        print("Please Enter Valid Choice")

        case 6:
            print("\n---- Dataset Statistics ----")

            if len(array) == 0:
                print("No data found.")

            else:
                if choice_no == 1:
                    flat = array.copy()
                elif choice_no == 2:
                    for row in array:
                        flat.extend(row)

                def stats_data(*args):
                    average = sum(args)/len(args)
                    return min(args),max(args),sum(args),average
                
                print("\nData Statistics:")
                data = stats_data(*flat)

                print("Minimum value:",data[0])
                print("Maximum value:",data[1])
                print("Sum of all valuea:",data[2])
                print("Average value:",data[3])

        case 7:
                    print("\n---- Exiting the program. Goodbye! ----\n")
                    break  
         
        case _:
              print("\nPlease enter valid option.")