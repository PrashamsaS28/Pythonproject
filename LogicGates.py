#This is a python program to take two inputs and return output according to the logic gates

#AND_gate1 function
def AND_gate1(x, y):
    if x==1 and y==1:
        and1=1
    else:
        and1=0
    return and1

#XOR_gate function
def XOR_gate(x, y):
    if x==y:
        xor=0
    else:
        xor=1
    return xor

#AND_gate2 function
def AND_gate2(xor, Cin):
    if xor==1 and Cin==1:
        and2=1
    else:
        and2=0
    return and2

#NOR_gate function
def NOR_gate(and1, and2):
    if and1==0 and and2==0:
        nor=1
    else:
        nor=0
    return nor

#NAND_gate function
def NAND_gate(Cin, xor):
    if Cin==1 and xor==1:
        nand=0
    else:
        nand=1
    return nand

#OR_gate function
def OR_gate(Cin, xor):
    if Cin==0 and xor==0:
        or_=0
    else:
        or_=1
    return or_

#AND_gate3 function
def AND_gate3(or_, nand):
    if or_==1 and nand==1:
        and3=1
    else:
        and3=0
    return and3

#NOT_gate function
def NOT_gate(nor):
    if nor==1:
        not_=0
    else:
        not_=1
    return not_





