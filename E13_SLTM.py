#Ejercicio_13 SLTM
# Constantes (por convencion, se escriben en mayusculas)
# SLTM
SALARIO_BASE = 3500.00          # Salario mensual en quetzales
BONO_PRODUCTIVIDAD = 500.00     # Bono mensual fijo
IMPUESTO = 0.12                 # 12% de impuesto sobre el salario

# Datos del empleado(variables)
# SLTM
nombre_empleado = "Sara Tipaz"
es_empleado_fijo = True

# Calculo del salario bruto (salario base + bono)
# SLTM
salario_bruto = SALARIO_BASE + BONO_PRODUCTIVIDAD

# Calculo del descuento por impuestos
# SLTM
descuento = salario_bruto * IMPUESTO

# Calculo del salario neto
# SLTM
salario_neto = salario_bruto - descuento

# SLTM
# Mostrar informacion
print('Nombre del empleado: ', nombre_empleado)
print('¿Empleado fijo?: ', es_empleado_fijo)
print('Salario Base: ', SALARIO_BASE)
print('Bono de productividad', BONO_PRODUCTIVIDAD)
print('Salario Bruto', salario_bruto)
print('Descuento por impuesto: ', descuento)
print('Salario neto: ', salario_neto)


