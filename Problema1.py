# JULY VIVIANA MATABANCHOY
# GRUPO: 213022
# PROGRAMA: INGENIERÍA DE SISTEMAS
# CÓDIGO FUENTE: AUTORÍA PROPIA

# ============================================ 
# Problema 1 - Nivel de compromiso de sesiones 
# ============================================ 

# --- DATOS: la matriz con 5 clientes --- 
# Cada fila es: [ID Cliente, Duración en segundos, Clics] 
sesiones = [
[1001, 210, 12], # Cliente 1 
[1002, 45, 2], # Cliente 2 
[1003, 130, 5], # Cliente 3 
[1004, 190, 9], # Cliente 4 
[1005, 55, 10], # Cliente 5 
] 

# --- FUNCIÓN: clasifica una sesión según duración y clics --- 
def clasificar_compromiso(duracion, clics): 
    if duracion > 180 and clics > 8: 
        return "Alto" 
    elif duracion < 60 or clics < 3: 
        return "Bajo" 
    else: 
        return "Medio" 

# --- PROGRAMA PRINCIPAL: recorre la matriz y muestra el informe --- 
print("=" * 40) 
print(" INFORME DE NIVEL DE COMPROMISO") 
print("=" * 40) 
print(f"{'ID Cliente':<12} {'Duración (s)':<15} {'Clics':<8} {'Nivel'}") 
print("-" * 40) 

for sesion in sesiones: 
    id_cliente = sesion[0] 
    duracion = sesion[1] 
    clics = sesion[2] 

    nivel = clasificar_compromiso(duracion, clics) 

    print(f"{id_cliente:<12} {duracion:<15} {clics:<8} {nivel}") 

print("=" * 40)

