from functools import reduce

menu_semanal = [
    {
        "dia": "lunes",
        "receta": "ensalada",
        "ingredientes": [
            {"nombre": "lechuga", "cantidad": 1, "unidad": "pieza"},
            {"nombre": "tomate", "cantidad": 2, "unidad": "pieza"}
        ]
    },
    {
        "dia": "martes",
        "receta": "pasta",
        "ingredientes": [
            {"nombre": "pasta", "cantidad": 200, "unidad": "gramos"},
            {"nombre": "tomate", "cantidad": 1, "unidad": "pieza"}
        ]
    }
]

inventario = [
    {"nombre": "tomate", "cantidad": 1, "unidad": "pieza"},
    {"nombre": "pasta", "cantidad": 100, "unidad": "gramos"}
]

def extraer_ingredientes(dia):
    return dia["ingredientes"]

ingredientes_dia = list(map(extraer_ingredientes, menu_semanal))

def unir(lista1, lista2):
    return lista1 + lista2

ingredientes = reduce(unir, ingredientes_dia)

def sin_claves(ingrediente):
    valores = (ingrediente["nombre"], ingrediente["unidad"])
    return (valores, ingrediente["cantidad"])

valor = list(map(sin_claves, ingredientes))

def eliminar_duplicados(acumulador, valor):
    valores, cantidad = valor
    if valores in acumulador:
        acumulador[valores] += cantidad
    else:
        acumulador[valores] = cantidad
    return acumulador

agrupados=reduce(eliminar_duplicados, valor, {})

valor_inventario = list(map(sin_claves, inventario))
agrupados_inventario = reduce(eliminar_duplicados, valor_inventario, {})

def calcular_faltante(clave):
    cantidad_menu=agrupados[clave]
    if clave in agrupados_inventario:
        cantidad_inventario=agrupados_inventario[clave]
    else:
        cantidad_inventario=0
    cantidad_faltante=cantidad_menu-cantidad_inventario
    return (clave, cantidad_faltante)

def hace_falta(valor):
    cantidad_faltante=valor[1]
    return cantidad_faltante>0

faltantes_resto=list(map(calcular_faltante, agrupados.keys()))
faltantes_filtrados=list(filter(hace_falta, faltantes_resto))

def lista_compras(valor):
    clave, cantidad=valor
    nombre, unidad=clave
    return {"nombre": nombre, "cantidad": cantidad, "unidad": unidad}

faltantes=list(map(lista_compras, faltantes_filtrados))
print(faltantes)