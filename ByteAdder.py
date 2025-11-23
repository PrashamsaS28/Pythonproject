#This is a python program to add the numbers in binary form upto 8 bit

#importing LogicGates
import LogicGates

#adder function
def adder(number1, number2):
    output_sum=0
    Cin=0
    Cout=0
    counter=-1
    list_=[]
    order=[]

    for i in range(len(number1)):
        x=number1[counter]
        y=number2[counter]

        #Adding the numbers in binary form according to the model
        xor=LogicGates.XOR_gate(x, y)#input x, y passing through XOR_gate
        and1=LogicGates.AND_gate1(x, y)#input x, y passing through AND_gate1
        and2=LogicGates.AND_gate2(xor, Cin)#output from xor & input Cin passing through AND_gate2
        nor=LogicGates.NOR_gate(and1, and2)#output from and1 & and2 passing through NOR_gate
        nand=LogicGates.NAND_gate(Cin, xor)#input Cin & output from xor passing through NAND_gate
        or_=LogicGates.OR_gate(Cin, xor)#input Cin & output from xor passing through OR_gate
        and3=LogicGates.AND_gate3(or_, nand)#output from or & nand passing through AND_gate3
        not_=LogicGates.NOT_gate(nor)#output from nor passing through NOT_gate
        output_sum=and3#output of sum=and3 according to the model
        Cout=not_#output of Cout=not_ according to the model
        Cin=Cout
        list_.append(output_sum)
        counter=counter-1

    reverse=-1
    for j in range(len(list_)):
        order.append(list_[reverse])
        reverse-=1
    return order#reversing the list
