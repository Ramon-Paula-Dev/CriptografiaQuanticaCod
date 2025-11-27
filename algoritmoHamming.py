from dataclasses import dataclass
import random as rd
import numpy as np
import math as mt

@dataclass
class Bases:
    Base_Z: str
    Base_X: str

@dataclass
class SimuQubit:
    QubitOne: str
    QubitZero: str
    QubitMore: str
    QubitMinus: str

@dataclass
class VectorQubit:
    Qubit: str
    Base: str
    

escolhaBases = Bases(Base_Z='baseZ', Base_X='baseX')
escolhaQubit = SimuQubit(QubitOne = "1", QubitZero = "0", QubitMore="+", QubitMinus="-")


def gereVectorAlice(qtd_bits):
    vectorAlice = []
    for _ in range(qtd_bits):
        baseSort = rd.choice([escolhaBases.Base_X, escolhaBases.Base_Z])
        if baseSort == escolhaBases.Base_Z:
            bitChoice = rd.choice([escolhaQubit.QubitOne, escolhaQubit.QubitZero])
        else:
            bitChoice = rd.choice([escolhaQubit.QubitMinus, escolhaQubit.QubitMore])
        vectorAlice.append(VectorQubit(Qubit=bitChoice, Base=baseSort))
    return vectorAlice;

def MedicaoBob(vectorAlice, qtd_bits):
    vectorBob = []
    for i in range(qtd_bits):
        baseSortBob = (rd.choice([escolhaBases.Base_X, escolhaBases.Base_Z]))
        qubitRecebido = vectorAlice[i]

        if baseSortBob == qubitRecebido.Base:
            vectorBob.append(qubitRecebido)
        else:
            if baseSortBob == escolhaBases.Base_X:
                vectorBob.append(VectorQubit(Qubit=rd.choice([escolhaQubit.QubitMinus,escolhaQubit.QubitMore]), Base=escolhaBases.Base_X))
            else:
                vectorBob.append(VectorQubit(Qubit=rd.choice([escolhaQubit.QubitZero,escolhaQubit.QubitOne]), Base=escolhaBases.Base_Z))
    return vectorBob

def comparacaoBase(vectorAlice, vectorBob, qtd_bits):
    #vectorPosicoesResultante =[]
    newVectorAlice = []
    newVectorBob = []
    posiErroManual = rd.sample(range(qtd_bits), k=1)
    #aq eu inseri apenas um erro numa posição aleatoria
    for i in range(qtd_bits):
        if i == posiErroManual:
            if vectorAlice[i].Base == escolhaBases.Base_X:
                newVectorBob.append(VectorQubit(Qubit=rd.choice([escolhaQubit.QubitOne, escolhaQubit.QubitZero]), Base=escolhaBases.Base_Z))
            else:
                newVectorBob.append(VectorQubit(Qubit=rd.choice([escolhaQubit.QubitMinus, escolhaQubit.QubitMore]), Base=escolhaBases.Base_X))
        else:
            if vectorAlice[i].Base == vectorBob[i].Base:
                #vectorPosicoesResultante.append(i)
                newVectorBob.append(VectorQubit(Qubit=vectorBob[i].Qubit, Base=vectorBob[i].Base))
        newVectorAlice.append(VectorQubit(Qubit=vectorAlice[i].Qubit, Base=vectorAlice[i].Base))

    return newVectorAlice, newVectorBob

def geraVectorExpoDois(qtdDados):
    vectorExpoDois = []
    r=1
    while(pow(2,r)<r+qtdDados+1):
        r+=1
    for i in range(r):
        vectorExpoDois.append(pow(2,i))
    return vectorExpoDois


def codHamming(vectorBob):
    vectorParidade = geraVectorExpoDois(len(vectorBob))

    for posiParidade in vectorParidade:
        vectorValorParidade =[]
        for pos in range(1, len(vectorBob)+1):
            if pos & posiParidade != 0:
                vectorValorParidade.append(vectorBob[pos-1])
        
        print(f"Paridade na posição {pos}: verifica {vectorValorParidade}")


        


    
    
    