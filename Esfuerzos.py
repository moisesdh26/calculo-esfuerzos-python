import math

def intro_programa():
    print("================================================================")
    print("      ALGORITMO PARA EL CÁLCULO DE ESFUERZOS NORMALES")
    print("================================================================")
    print("Descripción: Este programa calcula los esfuerzos normales")
    print("únicamente para tres casos específicos de la Tabla 1:")
    print("perfil tipo L, perfil tipo I y sección circular hueca.")
    print("Se ingresan dimensiones en metros y se determinan los")
    print("esfuerzos en puntos clave de cada geometría.")
    print("================================================================\n")
# ---------------------- PERFIL L ----------------------
def caso_L():
    print("\n   CÁLCULO DE ESFUERZOS: CASO A (PERFIL L)")
    print("======================================================")

    Mx, My = 100.0, 50.0

    try:
        b = float(input("Ingrese base b (m): "))
        h = float(input("Ingrese altura h (m): "))
        t = float(input("Ingrese espesor t (m): "))

        A_ext = b * h
        A_int = (b - t) * (h - t)

        x_ext, y_ext = b/2, h/2
        x_int, y_int = b - (b - t)/2, h - (h - t)/2

        A_total = A_ext - A_int

        x_bar = (A_ext*x_ext - A_int*x_int) / A_total
        y_bar = (A_ext*y_ext - A_int*y_int) / A_total

        Ix_ext = (b * h**3) / 12 + A_ext * (x_ext - x_bar)**2
        Iy_ext = (h * b**3) / 12 + A_ext * (y_ext - y_bar)**2

        Ix_int = ((b - t) * (h - t)**3) / 12 + A_int * (x_int - x_bar)**2
        Iy_int = ((h - t) * (b - t)**3) / 12 + A_int * (y_int - y_bar)**2

        Ix = Ix_ext - Ix_int
        Iy = Iy_ext - Iy_int

        nodos = {
            'a': (0, h), 'b': (t, h), 'c': (0, t), 'd': (t, t),
            'e': (t, t), 'f': (t, t), 'g': (b, t), 'h': (0, 0),
            'i': (0, 0), 'j': (b, 0)
        }

        print("\n--- RESULTADOS GEOMÉTRICOS ---")
        print(f"Centroide: Cx = {x_bar}, Cy = {y_bar}")
        print(f"Inercias:  Ix = {Ix}, Iy = {Iy}")

        print(f"\n{'Punto':<8} | {'Dist X':<15} | {'Dist Y':<15} | {'Total (Pa)':<15} | {'Estado'}")
        print("-" * 75)

        for etiqueta, (xp, yp) in nodos.items():
            dx = 0.0 if etiqueta in ['f', 'i'] else xp - x_bar
            dy = 0.0 if etiqueta in ['c', 'd'] else y_bar - yp

            sigma = ((-Mx * dy) / Ix) + ((-My * dx) / Iy)
            estado = "TENSIÓN" if sigma > 0 else "COMPRESIÓN"

            print(f"{etiqueta:<8} | {dx:>15.6f} | {dy:>15.6f} | {sigma:>15.2f} | {estado}")

    except Exception as error:
        print(f"Error: {error}")

# ---------------------- PERFIL I ----------------------
def caso_I():
    print("\n   CÁLCULO DE ESFUERZOS: CASO B (PERFIL I)")
    print("======================================================")

    Mx, My = 100.0, 50.0

    try:
        b = float(input("Ingrese base b (m): "))
        h = float(input("Ingrese altura h (m): "))
        t = float(input("Ingrese espesor t (m): "))

        A_sup = b * t
        A_web = t * (h - 2*t)
        A_inf = b * t

        y_sup = (h/2) - (t/2)
        y_web = 0
        y_inf = -((h/2) - (t/2))

        A_total = A_sup + A_web + A_inf

        x_bar = 0
        y_bar = (A_sup*y_sup + A_web*y_web + A_inf*y_inf) / A_total

        Ix = (
            (b*t**3)/12 + A_sup*(y_sup - y_bar)**2 +
            (t*(h-2*t)**3)/12 + A_web*(y_web - y_bar)**2 +
            (b*t**3)/12 + A_inf*(y_inf - y_bar)**2
        )

        Iy = (
            (t*b**3)/12 +
            ((h-2*t)*t**3)/12 +
            (t*b**3)/12
        )

        puntos = {
            'a': (-b/2, -h/2), 'b': (0, -h/2), 'c': (b/2, -h/2),
            'd': (-b/2, -(h-2*t)/2), 'e': (-t/2, -(h-2*t)/2),
            'f': (t/2, -(h-2*t)/2), 'g': (b/2, -(h-2*t)/2),
            'h': (-t/2, 0), 'i': (t/2, 0),
            'j': (-b/2, (h-2*t)/2), 'k': (-t/2, (h-2*t)/2),
            'l': (t/2, (h-2*t)/2), 'm': (b/2, (h-2*t)/2),
            'n': (-b/2, h/2), 'ñ': (0, h/2), 'o': (b/2, h/2)
        }

        print("\n--- RESULTADOS GEOMÉTRICOS ---")
        print(f"Centroide: Cx = {x_bar}, Cy = {y_bar}")
        print(f"Inercias:  Ix = {Ix}, Iy = {Iy}")

        print(f"\n{'Punto':<6} | {'Dist X':<15} | {'Dist Y':<15} | {'Total (Pa)':<15} | {'Estado'}")
        print("-" * 75)

        for etiqueta, (xp, yp) in puntos.items():
            dx = xp - x_bar
            dy = yp - y_bar

            sigma = ((-Mx * dy) / Ix) + ((-My * dx) / Iy)
            estado = "TENSIÓN" if sigma > 0 else "COMPRESIÓN"

            print(f"{etiqueta:<6} | {dx:>15.6f} | {dy:>15.6f} | {sigma:>15.2f} | {estado}")

    except Exception as error:
        print(f"Error: {error}")

# ---------------------- CIRCULAR ----------------------
def caso_circular():
    print("\n   CÁLCULO DE ESFUERZOS: CASO C (CIRCULO HUECO)")
    print("======================================================")

    Mx, My = 100.0, 50.0

    try:
        r_int = float(input("Ingrese radio int (m): "))
        r_ext = float(input("Ingrese radio ext (m): "))

        x_bar, y_bar = 0.0, 0.0

        I = (math.pi * (r_ext**4 - r_int**4)) / 4

        puntos = {
            'a': (0, -r_ext), 'b': (0, -r_int),
            'c': (-r_ext, 0), 'd': (-r_int, 0),
            'e': (r_int, 0), 'f': (r_ext, 0),
            'g': (0, r_int), 'h': (0, r_ext)
        }

        print("\n--- RESULTADOS ---")
        print(f"Centroide: Cx = {x_bar}, Cy = {y_bar}")
        print(f"Inercias:  Ix = {I}, Iy = {I}")

        print(f"\n{'Punto':<6} | {'Dist X':<15} | {'Dist Y':<15} | {'Total (Pa)':<15} | {'Estado'}")
        print("-" * 75)

        for etiqueta, (xp, yp) in puntos.items():
            dx = xp - x_bar
            dy = yp - y_bar

            sigma = ((-Mx * dy) / I) + ((-My * dx) / I)
            estado = "TENSIÓN" if sigma > 0 else "COMPRESIÓN"

            print(f"{etiqueta:<6} | {dx:>15.6f} | {dy:>15.6f} | {sigma:>15.2f} | {estado}")

    except Exception as error:
        print(f"Error: {error}")

# ---------------------- MENÚ ----------------------
def ejecutar():
    intro_programa()

    while True:
        print("\n--- MENÚ DE SELECCIÓN ---")
        print("a. Caso A (Perfil L)")
        print("b. Caso B (Perfil I)")
        print("c. Caso C (Circulo Hueco)")
        print("d. Salir")

        opcion = input("Seleccione una opción (a-d): ").lower()

        if opcion == 'a':
            caso_L()
        elif opcion == 'b':
            caso_I()
        elif opcion == 'c':
            caso_circular()
        elif opcion == 'd':
            print("Finalizando programa...")
            break
        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    ejecutar()