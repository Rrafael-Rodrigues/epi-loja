from calendar import monthrange
from datetime import date


def ler_inteiro(texto):
    entrada = input(texto).strip()
    if not entrada.isdecimal():
        return None
    return int(entrada)


def ler_decimal(texto):
    entrada = input(texto).strip().replace(',', '.')
    if not entrada.replace('.', '', 1).isdecimal():
        return None
    return float(entrada)


def converter_data(texto):
    partes = texto.split('/')
    if len(partes) != 3 or not all(parte.isdecimal() for parte in partes):
        return None
    dia, mes, ano = [int(parte) for parte in partes]
    if not 1 <= mes <= 12 or not 1 <= ano <= 9999:
        return None
    if not 1 <= dia <= monthrange(ano, mes)[1]:
        return None
    return date(ano, mes, dia)


def ler_data(texto):
    while True:
        entrada = input(texto).strip()
        if not entrada:
            return date.today()
        data = converter_data(entrada)
        if data is not None:
            return data
        print('Use o formato dd/mm/aaaa.')
