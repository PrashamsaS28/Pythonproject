#This is a python program to convert decimal input to binary form

#conversion1 function
def conversion1(number):
    list1=[]
    remainder=0
    
    for i in range(8):
        remainder=number%2
        list1.append(remainder)
        number=number//2
        
    count=-1
    list2=[]
    
    for j in range(len(list1)):
        list2.append(list1[count])
        count-=1
        
    return list2

#conversion2 function
def conversion2(list2):
    list3=[]
    
    for l in range(len(list2)):
        binary_value=str(list2[l])
        list3.append(binary_value)
    number=("".join(list3))
    
    return number 
