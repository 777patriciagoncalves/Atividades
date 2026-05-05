nota1=float(input("digite nota do primeiro tremestre"))
nota2=float(input("digite nota do segundo trimestre"))
nota3=float(input("digite nota do terceiro trimestre"))
media=(nota1+nota2+nota3) /3 
if media >= 0 and media <= 4.0:
     print("reprovado")
elif nota > 5 and nota <=6.9:
     print("recuperação")
else:
     print("aprovado")
