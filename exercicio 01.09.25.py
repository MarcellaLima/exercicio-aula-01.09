#num 1

aluno = {
    "nome":"Amanda",
    "curso":"Fisioterapia",
    "idade":25
}
#print(aluno["nome"])

#num2 

aluno = {
    "nome":"Amanda",
    "curso":"Fisioterapia",
    "idade":25
}
aluno.update({"nota": "9.5"})
aluno.pop("idade")
print(aluno)

#num3

produtos = {"arroz":"R$15.90","feijao":"R$9.50", "macarrao":"R$4.20"}
for chave,valor in produtos.items():    
    print(chave,valor)

#num4

if "curso" in aluno:
  print("Sim, curso é uma das chaves presentes no dicionario")

#num5

Turma = {
    "Aluno1" : {
        "nome":"Aline",
        "nota":"9.5",
    }, 

    "Aluno2" : {
        "nome":"Rodrigo",
        "nota":"7.5",
}

}

print((Turma["Aluno1"]["nome"]), (Turma["Aluno2"]["nota"]))


#num 6

carro = {
    "marca":"Fiat",
    "modelo":"Strada",
    "ano":2025
}
carro.update({"cor": "preto"})
print(carro)

Notas =  {
    "Aluno1" : {
        "Aline":"9.5",
    }, 

    "Aluno2" : {
        "Vitor":"7.5",
    }, 

    "Aluno3" : {
        "Carlos":"6.0",
}

}

print(Notas["Aluno1"]["Aline"])
Notas.pop("Aluno2")
print(Notas)






