def calcular_vuelto(total, pagado):
    """
    Calcula el vuelto óptimo usando billetes y monedas peruanas.
    
    Args:
        total: Monto total a pagar
        pagado: Monto pagado por el cliente
    
    Returns:
        Diccionario con la cantidad de cada denominación
    """
    # Denominaciones peruanas en orden descendente (en soles)
    denominaciones = [200, 100, 50, 20, 10, 5, 2, 1, 0.50, 0.20, 0.10, 0.05]
    nombres = {
        200: "Billetes de S/ 200",
        100: "Billetes de S/ 100",
        50: "Billetes de S/ 50",
        20: "Billetes de S/ 20",
        10: "Billetes de S/ 10",
        5: "Monedas de S/ 5",
        2: "Monedas de S/ 2",
        1: "Monedas de S/ 1",
        0.50: "Monedas de S/ 0.50",
        0.20: "Monedas de S/ 0.20",
        0.10: "Monedas de S/ 0.10",
        0.05: "Monedas de S/ 0.05"
    }
    
    # Calcular vuelto
    vuelto = round(pagado - total, 2)
    
    if vuelto < 0:
        print("Error: El monto pagado es insuficiente.")
        return None
    
    if vuelto == 0:
        print("No hay vuelto. Pago exacto.")
        return {}
    
    # Algoritmo para calcular las denominaciones
    resultado = {}
    vuelto_restante = vuelto
    
    for denom in denominaciones:
        if vuelto_restante >= denom:
            cantidad = int(vuelto_restante / denom)
            resultado[denom] = cantidad
            vuelto_restante = round(vuelto_restante - (denom * cantidad), 2)
    
    return resultado, vuelto, nombres


def mostrar_vuelto(total, pagado):
    """
    Muestra el vuelto de forma detallada.
    """
    print("=" * 50)
    print("CALCULADORA DE VUELTO - MONEDAS PERUANAS")
    print("=" * 50)
    print(f"Total a pagar: S/ {total:.2f}")
    print(f"Monto pagado:  S/ {pagado:.2f}")
    print("-" * 50)
    
    resultado = calcular_vuelto(total, pagado)
    
    if resultado is None:
        return
    
    if not resultado[0]:
        return
    
    desglose, vuelto_total, nombres = resultado
    
    print(f"VUELTO: S/ {vuelto_total:.2f}")
    print("-" * 50)
    print("Desglose:")
    
    for denom, cantidad in desglose.items():
        print(f"  {nombres[denom]}: {cantidad}")
    
    print("=" * 50)


# Ejemplo de uso
if __name__ == "__main__":
    # Ejemplo 1
    mostrar_vuelto(total=40, pagado=100)
    
    print("\n")
    
    # Ejemplo 2
    mostrar_vuelto(total=23.80, pagado=50)
    
    print("\n")
    
    # Modo interactivo (descomenta para usar)
    # try:
    #     total = float(input("Ingrese el total a pagar: S/ "))
    #     pagado = float(input("Ingrese el monto pagado: S/ "))
    #     mostrar_vuelto(total, pagado)
    # except ValueError:
    #     print("Error: Ingrese valores numéricos válidos.")