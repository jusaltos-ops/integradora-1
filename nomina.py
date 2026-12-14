# Programación I
# Autor: [JUAN SALTOS FAJARDO]
# ============================================
# FUNCIÓN PARA VALIDAR TEXTO
# ============================================
def validar_texto(mensaje):
    """Pide un texto que no puede estar vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            print("  ERROR: este dato no puede quedar vacío. Intente de nuevo.")
        elif texto.replace(" ", "").isalpha():
            return texto
        else:
            print("El texto solo debe contener letras. Intente nuevamente.")

# ============================================
# FUNCIÓN PARA VALIDAR CÉDULA ECUATORIANA
# ============================================
def validar_cedula(cedula):
    """Valida que la cédula ecuatoriana sea correcta"""
    
    # 1. Verificar longitud (10 dígitos)
    if len(cedula) != 10:
        print(f"La cédula debe tener exactamente 10 dígitos. Ingresaste {len(cedula)}.")
        return False
    
    # 2. Verificar que todos sean números
    if not cedula.isdigit():
        print("La cédula solo debe contener números, no letras ni símbolos.")
        return False
    
    # 3. Verificar provincia (primeros 2 dígitos entre 01-24 o 30)
    provincia = int(cedula[0:2])
    if provincia < 1 or provincia > 24 and provincia != 30:
        print(f"Provincia inválida: {provincia:02d}. Debe estar entre 01 y 24, o ser 30.")
        return False
    
    # 4. Verificar tercer dígito (debe ser menor a 6)
    if int(cedula[2]) >= 6:
        print(f"Tercer dígito inválido: {cedula[2]}. Debe ser menor a 6.")
        return False
    
    # 5. Calcular dígito verificador
    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
    suma = 0
    
    for i in range(9):
        producto = int(cedula[i]) * coeficientes[i]
        if producto > 9:
            producto -= 9
        suma += producto
    
    # 6. Calcular dígito verificador
    residuo = suma % 10
    if residuo == 0:
        digito_verificador = 0
    else:
        digito_verificador = 10 - residuo
    
    # 7. Comparar con el décimo dígito de la cédula
    if digito_verificador == int(cedula[9]):
        return True
    else:
        print(f"Dígito verificador incorrecto. Esperado: {digito_verificador}, ingresaste: {cedula[9]}.")
        return False


# ============================================
# PROGRAMA PRINCIPAL
# ============================================
print("=" * 50)
print("SISTEMA DE NÓMINA MENSUAL")
print("=" * 50)
print()

# --- INGRESO DE DATOS ---
print("INGRESO DE DATOS DEL EMPLEADO")
print("-" * 50)

nombre = validar_texto("Nombre del empleado: ")

# Validar cédula
while True:
    cedula = input("Número de cédula (10 dígitos): ")
    if validar_cedula(cedula):
        print("Cédula válida")
        break
    else:
        print("  Intente nuevamente.\n")

cargo = validar_texto("Cargo del empleado: ")

# Validar sueldo base
while True:
    try:
        sueldo_base = float(input("Sueldo base mensual (USD): "))
        if sueldo_base <= 0:
            print("El sueldo debe ser mayor a 0.")
        else:
            break
    except ValueError:
        print("Error: Ingrese solo números (ejemplo: 500.00)")

# Validar horas extra
while True:
    try:
        horas_extra = int(input("Horas extra trabajadas en el mes: "))
        if horas_extra < 0:
            print("Las horas extra no pueden ser negativas.")
        elif horas_extra > 60:
            print("Las horas extra no pueden superar 60 horas al mes.")
        else:
            break
    except ValueError:
        print("Error: Ingrese solo números enteros (ejemplo: 10)")

# Validar bono
while True:
    try:
        bono = float(input("Bono adicional (USD, 0 si no tiene): "))
        if bono < 0:
            print("El bono no puede ser negativo.")
        else:
            break
    except ValueError:
        print("Error: Ingrese solo números (ejemplo: 50.00)")

# --- CÁLCULOS ---
print()
print("CALCULANDO NÓMINA...")
print("-" * 50)

# 1. Valor de la hora
valor_hora = sueldo_base / 240

# 2. Pago de horas extra (con recargo del 50%)
pago_horas_extra = horas_extra * valor_hora * 1.5

# 3. Total de ingresos
total_ingresos = sueldo_base + pago_horas_extra + bono

# 4. Aporte al IESS (9.45%)
aporte_iess = total_ingresos * 0.0945

# Validar anticipos
while True:
    try:
        anticipos = float(input("Anticipos o préstamos a descontar (USD): "))
        if anticipos < 0:
            print("Los anticipos no pueden ser negativos.")
        elif anticipos > total_ingresos:
            print(f"Los anticipos (${anticipos:.2f}) no pueden ser mayores al total de ingresos (${total_ingresos:.2f}).")
        else:
            break
    except ValueError:
        print("Error: Ingrese solo números (ejemplo: 100.00)")

# 5. Total de descuentos
total_descuentos = aporte_iess + anticipos

# 6. Sueldo neto
sueldo_neto = total_ingresos - total_descuentos

# Clasificar por rango
if sueldo_neto < 500:
    rango = "BAJO"
elif sueldo_neto <= 1000:
    rango = "MEDIO"
else:
    rango = "ALTO"

# --- MOSTRAR RECIBO ---
print()
print("=" * 50)
print("RECIBO DE NÓMINA")
print("=" * 50)
print(f"Empleado: {nombre}")
print(f"Cédula:   {cedula}")
print(f"Cargo:    {cargo}")
print("-" * 50)
print("INGRESOS:")
print(f"  Sueldo base:         ${sueldo_base:.2f}")
print(f"  Horas extra ({horas_extra}h):     ${pago_horas_extra:.2f}")
print(f"  Bono adicional:      ${bono:.2f}")
print(f"  TOTAL INGRESOS:      ${total_ingresos:.2f}")
print("-" * 50)
print("DESCUENTOS:")
print(f"  Aporte IESS (9.45%): ${aporte_iess:.2f}")
print(f"  Anticipos:           ${anticipos:.2f}")
print(f"  TOTAL DESCUENTOS:    ${total_descuentos:.2f}")
print("=" * 50)
print(f"SUELDO NETO A RECIBIR: ${sueldo_neto:.2f}")
print(f"RANGO SALARIAL:        {rango}")
print("=" * 50)