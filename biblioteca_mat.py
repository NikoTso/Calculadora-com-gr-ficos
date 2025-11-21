import math
import random as rd

def somar(a,b):
    result = a+b
    return result

def subtrair(a,b):
    result = a-b
    return result

def aleatorio(a,b):
    aleat = rd.randint(a,b)
    return aleat

def multiplicar(a,b):
    result = a*b
    return result

def dividir(a,b):
    result = a/b
    return result

def seno(a):
    sen = math.sin(a)
    return sen

def cosseno(a):
    coss = math.cos(a)
    return coss

def tangente(a):
    tg = seno(a)/cosseno(a)
    return tg

