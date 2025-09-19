import math
import random
import time
import numpy as np
from scipy.special import erfinv 

P = 0

while True:
    try:
        P = int(input("Capacidad de aeropuerto (P): "))

        break
    except ValueError:
        print("\nError: Solo se permiten numeros enteros.\n")
        continue

HV = 9999999

A = 0
AC = 0
AR = 0
CC = 0
T = 0
TC = 0
STO = 0
TF = 30 * 24 * 60 * 60
TPLL = 0
TPS = [HV] * P


i = -1
j = -1

def resultados():
    global AC
    global AR
    global STO

    print("\n\n### Resultados ###\n\n")

    AC = (AC * 100) / CC

    print(f"Total de aviones por Capacidad: {AC}")
    print(f"Total de aviones Redireccionados: {AR}")
    print(f"Total de tiempo con la pista llena: {STO}")

def obtener_IA(): 
    R = random.uniform(0, 1)  
    a = 4121.5385
    b = 1092.2992
    valor =  a + b * np.sqrt(2) * erfinv(2*R - 1)
    print(f"\nIA: {valor}\n")
    return valor

def obtener_TT():
    R = random.uniform(0,1)
    a = 3739.2857
    b = 907.3116
    TT = a+b* np.sqrt(2) *erfinv(2*R-1)
    print(f"\nTT: {TT}\n")
    return TT * 2


def obtener_menor_tps(lista):
    MEN = HV
    minTPSListaIndex = -1

    for j in range(len(lista)):
        if lista[j] < MEN:
            print(f"\nj: {j}, lista: {lista}\n")
            MEN = lista[j]
            minTPSListaIndex = j
    return minTPSListaIndex


def obtener_primer_TPS_libre(lista):

    for j in range(len(lista)):
        if lista[j] == HV:
            return j
    return HV

def llegada():
    global T
    global TPLL
    global TC
    global TT
    global A
    global CC
    global AC
    global TPS

    T = TPLL
    IA = obtener_IA()
    TPLL = T + IA
    if arrepentimiento():
         return
    else: 
        TC = T

    A = A + 1
    CC = CC + 1
    AC = AC + (A / P)
    i = obtener_primer_TPS_libre(TPS)
    if i == HV:
        return
    TT = obtener_TT()
    TPS[i] = T + TT
    
    
def salida(i):
    global T
    global TPS
    global A
    global STO
    global CC
    global AC

    
    T = TPS[i]
    if A == P:
        STO = STO + (T - TC)
    A = A - 1
    CC = CC + 1
    AC = AC + (A / P)
    TPS[i] = HV

def arrepentimiento():
    global AR

    if A == P:
        AR = AR + 1
        return True
    else:
        return False

def realizar_simulacion():
    global i
    global T
    global TF
    global A
    global TPLL
    global AR
    global TPS


    while True:
        i = obtener_menor_tps(TPS)

        if TPLL <= TPS[i]:
            llegada()
        else:
            salida(i)

        if T < TF:
            continue
        else:
            if A != 0:
                TPLL = HV
                continue
            else:
                break

    resultados()

def main():
    print("\n\n### Comenzando simulacion ###\n\n")
    realizar_simulacion()
    print("\nFinalizando simulacion...")


if __name__ == "__main__":
    main()