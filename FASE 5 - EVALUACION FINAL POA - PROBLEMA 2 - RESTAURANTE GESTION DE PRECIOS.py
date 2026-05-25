# =============================================================
# NOMBRE DEL ESTUDIANTE: ALEX JEFFERSON RAMIREZ LEMOS
# CURSO: FUNDAMENTOS DE PROGRAMACION - 2026
# GRUPO: 213022_190
# CODIGO FUENTE: AUTORIA PROPIA
# PROBLEMA 2: SE GESTIONAN LOS PRECIOS DE UN MENÚ DE RESTAURANTE
# FASE 5: EVALUACION FINAL POA
# =============================================================

# =============================================================
# RESTAURANTE "LAS DELICIAS DE DOÑA REBECA"
# =============================================================
# En el restaurante "Las Delicias de Doña Rebeca", se gestionan los precios de los platos del menú.
# El menú se compone de varios platos, cada uno con un precio específico.

# --- CONFIGURACIÓN INICIAL DE LA PROMOCIÓN ---

CATEGORIA_OBJETIVO = "Plato Fuerte"
UMBRAL_PRECIO   = 30000   #SOLO SE APLICA EL DESCUENTO SI EL PRECIO DEL PLATO ES MAYOR A ESTE UMBRAL
DESCUENTO        = 0.15     #15% DE DESCUENTO

# --- MATRIZ DEL MENÚ: [NOMBRE, CATEGORIA, PRECIO BASE] ---
MENU = [
    ["Arroz con Longaniza",         "Plato Fuerte", 55000],
    ["Sancocho de Pescado",         "Plato Fuerte", 35000],
    ["Bocachico Frito",             "Plato Fuerte", 40000],
    ["Bocachico Sudado",            "Plato Fuerte", 40000],
    ["Doncella Sudada",             "Plato Fuerte", 40000],
    ["Guarapo con Limon",           "Bebida",       15000],
    ["Jugo de Borojo",              "Bebida",       12000],
    ["Jugo de Lulo",                "Bebida",       10000]
]
   
# =============================================================
# MÓDULO - FUNCIONES DE GESTIÓN DE PRECIOS: calcular_precio_final
# Recibe la categoria y el precio base de un plato
# Devuelve el precio final aplicando el descuento si corresponde
# o el precio base si no se cumplen las condiciones para el descuento
# =============================================================
def calcular_precio_final(categoria, precio_base):
    """
    Aplica un 15% de descuento cuando:
    - La categoría coincide con la CATEGORIA_OBJETIVO
    - El precio base es mayor que el UMBRAL_PRECIO
    En caso contrario, devuelve el precio base sin descuento.
    """
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        precio_final = precio_base * (1 - DESCUENTO)
    else:
        precio_final = precio_base
    return precio_final

# =============================================================
# SALIDA: MOSTRAR PRECIOS FINALES DE LOS PLATOS DEL MENÚ
# =============================================================
def mostrar_menu(menu):
    encabezado = f"\n{'=' * 65}"
    print(encabezado)
    print("RESTAURANTE 'LAS DELICIAS DE DOÑA REBECA' - MENÚ ACTUALIZADO")
    print(f"{'=' * 65}")
    print(f"  Promoción: {int(DESCUENTO * 100)}% de descuento en '{CATEGORIA_OBJETIVO}'")
    print(f"  (precio base mayor a ${UMBRAL_PRECIO})")
    print(f"{'=' * 65}")
    print(f"   {'PRODUCTO':<25} {'CATEGORÍA':<15} {'P. BASE':>10} {'P. FINAL':>10}  {'PROMO' :<6}")
    print(f"  {'-'*25} {'-'*15} {'-'*10} {'-'*10}  {'-'*6}")
    
    for producto in menu:
        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(categoria, precio_base)
        tiene_descuento = "Sí" if precio_final < precio_base else "No"
        
        print(
            f"  {nombre:<25} {categoria:<15} ${precio_base:>9.2f} ${precio_final:>9.2f}  {tiene_descuento:<6}"
            
        )
    print(f"{'=' * 65}")
    
# =============================================================
# PUNTO DE ENTRADA: EJECUTAR EL PROGRAMA
# =============================================================
if __name__ == "__main__":
    mostrar_menu(MENU)