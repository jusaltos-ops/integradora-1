# integradora-1
nomina.py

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
@@ -65,7 +78,7 @@ def validar_cedula(cedula):
print("INGRESO DE DATOS DEL EMPLEADO")
print("-" * 50)

nombre = input("Nombre del empleado: ")
nombre = validar_texto("Nombre del empleado: ")

# Validar cédula
while True:
@@ -76,7 +89,7 @@ def validar_cedula(cedula):
    else:
        print("  Intente nuevamente.\n")

cargo = input("Cargo del empleado: ")
cargo = validar_texto("Cargo del empleado: ")

# Validar sueldo base
while True:
