import sys

operande1 = float(sys.argv[1]) #ex 5
operateur =sys.argv[2]  #(+, -, * ou /)
operande2 =float(sys.argv[3]) #ex 2

if operateur == "+":
    print (operande1 + operande2)
