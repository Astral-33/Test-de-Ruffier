txt_res = []
txt_res.append('Bajo. Visita a tu doctor de inmediato.')
txt_res.append('Satisfactorio. Visita a un doctor')
txt_res.append('Promedio. Considera programar algunas pruebas adicionales con tu doctor.')
txt_res.append('Mas alto que el promedio.')
txt_res.append('Alto.')

def ruffier_index(P1, P2, P3):
    P1, P2, P3 = int(P1), int(P2), int(P3)
    ruffier = (4 * (P1 + P2 + P3) - 200) / 10
    return ruffier

def neud_level(age):
    n = (min(15, age)-7)//2
    x = 21 - 1.5 * n
    return x

def ruffier_result(r_index):
    if r_index <= 0:
        return txt_res[0]
    elif r_index <= 5:
        return txt_res[1]
    elif r_index <= 10:
        return txt_res[2]
    elif r_index <= 15:
        return txt_res[3]
    else:
        return txt_res[4]

def test(P1, P2, P3, age):
    index = ruffier_index(P1, P2, P3)
    result_text = ruffier_result(index)
    return index, result_text