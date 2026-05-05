nota=float(input("digite a nota do aluno:"))

if nota >= 0 and nota <= 5.5:
        print("não atendido")

elif nota > 5.5 and nota <=6.5:
        print("regular")

elif nota> 6.5 and nota <=10:
        print("atendido")

else:
        print("Número não condiz com uma nota de 0 a 10")
    