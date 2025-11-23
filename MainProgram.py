#This is the python program that takes two inputs from the user and adds them up in binary form upto 8 bit

#importing DecimalBinaryConverter and ByteAdder
import DecimalBinaryConverter
import ByteAdder

print("")
print("WELCOME TO THE PROGRAM !")#welcome message
print("------------------------")
print("")
start=input("PRESS ENTER TO START !")

while True:
    print("")
    #Asking the user to input two numbers
    number1=int(input("Please enter the first number: "))
    number2=int(input("Please enter the second number: "))
    print("")

    #if condition 
    if(number1>=0 and number1<=255 and number2>=0 and number2<=255):
        number_1=DecimalBinaryConverter.conversion1(number1)
        number_2=DecimalBinaryConverter.conversion1(number2)
        add=ByteAdder.adder(number_1, number_2)

        sum_decimal=number1+number2
        sum_binary=DecimalBinaryConverter.conversion2(add)
        
        print("--------------------------------------------------------------------")
        print("The decimal sum of the numbers you've entered", "(", number1, "+", number2,")", "=", sum_decimal)
        print("The binary conversion of decimal sum", "(", sum_decimal, ")", "=",sum_binary)#Displaying the result
        print("--------------------------------------------------------------------")
        print("")

    #elif condition
    elif(number1<0 or number1>255 or number2<0 or number2>255):
        print("ERROR !")#error message
        print("Please enter the number between 0 to 255 !")
        print("")
    
    print("Do you want to continue ?")
    continue_program=input("Type your answer in yes/no: ").lower()
    #if condition
    if continue_program=="no":
         print("")
         print("---------------------------------")
         print("THANK YOU FOR USING THE PROGRAM !")#thank you message
         break
        
        
                
