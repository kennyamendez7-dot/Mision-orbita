# ============================================================
# Archivo: mision_orbita.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCV6
# Integrante: Kennya Mendez
# Fecha: 30/11/2026
# Versión: 1.0
# Descripción: Sistema integrado Misión Órbita.
# ============================================================

# Datos fijos de destinos, actividades y resultados
DESTINOS = (("Luna", 3), ("Marte", 5), ("Europa", 7))
ACTIVIDADES = (("Analizar terreno", 0, 8, 0, 10),
               ("Recolectar muestra", 0, 12, 2, 20),
               ("Realizar observación", 0, 5, 0, 8),
               ("Sobrevolar la zona", 15, 3, 0, 25))
RECURSOS = ("combustible", "oxígeno", "energía", "provisiones")
RECURSOS_VITALES = ("oxígeno", "energía", "provisiones")
RESULTADOS = ("Regreso exitoso", "Regreso interrumpido", "Tripulación varada",
              "No autorizada", "No planificada")

# Posiciones de las estructuras de datos
DES_NOMBRE = 0
DES_DIAS = 1
ACT_NOMBRE = 0
ACT_COMBUSTIBLE = 1
ACT_ENERGIA = 2
ACT_PROVISIONES = 3
ACT_PUNTOS = 4
COMBUSTIBLE = 0
OXIGENO = 1
ENERGIA = 2
PROVISIONES = 3
BIT_NUMERO = 0
BIT_ACTIVIDAD = 1
BIT_PUNTOS = 2
MIS_NUMERO = 0
MIS_NOMBRE = 1
MIS_DESTINO = 2
MIS_RESULTADO = 3
MIS_PUNTOS = 4

# Consumos diarios y reservas de los avances anteriores
FUEL_COST_DAY = 8
OXYGEN_COST_PERSON_DAY = 2
ENERGY_COST_DAY = 5
SUPPLIES_COST_PERSON_DAY = 1
TRAVEL_LEGS = 2
FUEL_RESERVE = 10
OXYGEN_RESERVE = 5
ENERGY_RESERVE = 10
SUPPLIES_RESERVE = 3
MIN_FUEL_MARGIN = 10
SUCCESS = 0
INTERRUPTED = 1
STRANDED = 2
UNAUTHORIZED = 3
UNPLANNED = 4


# Componente A: Preparación y autorización
def mostrar_destinos():
    print("Destinos disponibles:")
    for index in range(len(DESTINOS)):
        destination = DESTINOS[index]
        print(f"{index + 1}. {destination[DES_NOMBRE]} ({destination[DES_DIAS]} días)")


def leer_recursos():
    resources = []
    for resource in RECURSOS:
        amount = int(input(f"Cantidad disponible de {resource}: "))
        resources.append(amount)
    return resources


def calcular_requeridos(dias_viaje, tripulantes):
    fuel_required = dias_viaje * FUEL_COST_DAY * TRAVEL_LEGS + FUEL_RESERVE
    oxygen_required = dias_viaje * OXYGEN_COST_PERSON_DAY * TRAVEL_LEGS * tripulantes + OXYGEN_RESERVE
    energy_required = dias_viaje * ENERGY_COST_DAY * TRAVEL_LEGS + ENERGY_RESERVE
    supplies_required = dias_viaje * tripulantes * TRAVEL_LEGS * SUPPLIES_COST_PERSON_DAY + SUPPLIES_RESERVE
    required_resources = [fuel_required, oxygen_required, energy_required, supplies_required]
    return required_resources


def mostrar_resumen(nombre_mision, nombre_destino, dias_viaje, tripulantes, disponibles, requeridos):
    print(f"Misión: {nombre_mision}")
    print(f"Destino: {nombre_destino}")
    print(f"Duración del viaje de ida: {dias_viaje} días")
    print(f"Tripulantes: {tripulantes}")
    for index in range(len(RECURSOS)):
        print(f"{RECURSOS[index].capitalize()}: disponible {disponibles[index]} | requerido {requeridos[index]}")
    fuel_margin = disponibles[COMBUSTIBLE] - requeridos[COMBUSTIBLE]
    print(f"Margen adicional de combustible: {fuel_margin} unidades")
    if fuel_margin < MIN_FUEL_MARGIN:
        print("Advertencia: el margen adicional de combustible es bajo.")


def autorizar_lanzamiento(disponibles, requeridos):
    authorized = True
    # Todos los recursos deben alcanzar para ambos trayectos y las reservas.
    for index in range(len(RECURSOS)):
        if disponibles[index] < requeridos[index]:
            authorized = False
    return authorized


# Componente B: Viaje de ida y simulación del trayecto
def calcular_consumo_diario(tripulantes):
    daily_oxygen = tripulantes * OXYGEN_COST_PERSON_DAY
    daily_supplies = tripulantes * SUPPLIES_COST_PERSON_DAY
    daily_consumption = [FUEL_COST_DAY, daily_oxygen, ENERGY_COST_DAY, daily_supplies]
    return daily_consumption


def viajar_al_destino(recursos, dias_viaje, tripulantes):
    daily_consumption = calcular_consumo_diario(tripulantes)
    for index in range(len(RECURSOS)):
        recursos[index] -= daily_consumption[index] * dias_viaje
    return recursos


def recursos_alcanzan(recursos, consumo):
    enough = True
    for index in range(len(RECURSOS)):
        if recursos[index] < consumo[index]:
            enough = False
    return enough


def simular_trayecto(recursos, dias, tripulantes):
    daily_consumption = calcular_consumo_diario(tripulantes)
    completed_days = 0
    return_active = True
    # Solo se descuenta un día cuando todos los recursos alcanzan.
    while completed_days < dias and return_active:
        if recursos_alcanzan(recursos, daily_consumption):
            for index in range(len(RECURSOS)):
                recursos[index] -= daily_consumption[index]
            completed_days += 1
            print(f"Día {completed_days} | Combustible: {recursos[COMBUSTIBLE]} | "
                  f"Oxígeno: {recursos[OXIGENO]} | Energía: {recursos[ENERGIA]} | "
                  f"Provisiones: {recursos[PROVISIONES]}")
        else:
            return_active = False
    return completed_days


def mostrar_recursos(recursos):
    print("Recursos restantes:")
    for index in range(len(RECURSOS)):
        print(f"- {RECURSOS[index].capitalize()}: {recursos[index]} unidades")


# Componente C: Exploración científica y bitácora
def mostrar_menu_actividades():
    for index in range(len(ACTIVIDADES)):
        print(f"{index + 1}. {ACTIVIDADES[index][ACT_NOMBRE]}")
    print(f"{len(ACTIVIDADES) + 1}. Finalizar exploración")


def explorar(recursos):
    print("=== EXPLORACIÓN ===")
    activity_log = []
    continue_choice = True
    while continue_choice:
        mostrar_menu_actividades()
        activity = int(input("Seleccione una actividad: "))
        # La tupla permite consultar los costos sin repetir el mismo bloque por actividad.
        if 1 <= activity <= len(ACTIVIDADES):
            selected_activity = ACTIVIDADES[activity - 1]
            if (recursos[COMBUSTIBLE] >= selected_activity[ACT_COMBUSTIBLE] and
                recursos[ENERGIA] >= selected_activity[ACT_ENERGIA] and
                recursos[PROVISIONES] >= selected_activity[ACT_PROVISIONES]):
                recursos[COMBUSTIBLE] -= selected_activity[ACT_COMBUSTIBLE]
                recursos[ENERGIA] -= selected_activity[ACT_ENERGIA]
                recursos[PROVISIONES] -= selected_activity[ACT_PROVISIONES]
                activity_log.append([len(activity_log) + 1, selected_activity[ACT_NOMBRE], selected_activity[ACT_PUNTOS]])
                print(f"Actividad realizada: {selected_activity[ACT_NOMBRE]}. Puntos obtenidos: {selected_activity[ACT_PUNTOS]}")
            else:
                print("Recursos insuficientes para realizar la actividad. La exploración finaliza.")
                continue_choice = False
        elif activity == len(ACTIVIDADES) + 1:
            print("Exploración finalizada por la tripulación.")
            continue_choice = False
        else:
            print("Opción no válida.")
    return activity_log


def contar_actividad(bitacora, nombre_actividad):
    completed_activities = 0
    for row in bitacora:
        if row[BIT_ACTIVIDAD] == nombre_actividad:
            completed_activities += 1
    return completed_activities


def calcular_puntos(bitacora):
    scientific_points = 0
    for row in bitacora:
        scientific_points += row[BIT_PUNTOS]
    return scientific_points


def mostrar_resumen_exploracion(bitacora, recursos):
    collected_samples = contar_actividad(bitacora, "Recolectar muestra")
    scientific_points = calcular_puntos(bitacora)
    print(f"Actividades realizadas: {len(bitacora)}")
    print(f"Muestras recolectadas: {collected_samples}")
    print(f"Puntos científicos: {scientific_points}")
    mostrar_recursos(recursos)


# Componente D: Regreso y supervivencia
def puede_regresar(recursos, dias_viaje):
    fuel_required = dias_viaje * FUEL_COST_DAY
    can_return = recursos[COMBUSTIBLE] >= fuel_required
    return can_return


def calcular_supervivencia(recursos, tripulantes):
    oxygen_days = recursos[OXIGENO] // (tripulantes * OXYGEN_COST_PERSON_DAY)
    energy_days = recursos[ENERGIA] // ENERGY_COST_DAY
    supplies_days = recursos[PROVISIONES] // (tripulantes * SUPPLIES_COST_PERSON_DAY)
    days_per_resource = [oxygen_days, energy_days, supplies_days]
    return days_per_resource


def obtener_limitantes(dias_por_recurso, minimo):
    limiting_resources = []
    for index in range(len(RECURSOS_VITALES)):
        if dias_por_recurso[index] == minimo:
            limiting_resources.append(RECURSOS_VITALES[index])
    return limiting_resources


def regresar(recursos, dias_viaje, tripulantes):
    print("=== REGRESO ===")
    if puede_regresar(recursos, dias_viaje):
        completed_days = simular_trayecto(recursos, dias_viaje, tripulantes)
        if completed_days == dias_viaje:
            print("La tripulación regresó exitosamente a la Tierra.")
            mostrar_recursos(recursos)
            result = RESULTADOS[SUCCESS]
        else:
            interrupted_day = completed_days + 1
            print(f"El regreso se interrumpió en el día {interrupted_day}.")
            daily_consumption = calcular_consumo_diario(tripulantes)
            for index in range(len(RECURSOS)):
                if recursos[index] < daily_consumption[index]:
                    print(f"Recurso insuficiente: {RECURSOS[index]}")
            print("La tripulación no completó el regreso.")
            result = RESULTADOS[INTERRUPTED]
    else:
        print("La tripulación quedó varada en el destino.")
        days_per_resource = calcular_supervivencia(recursos, tripulantes)
        for index in range(len(RECURSOS_VITALES)):
            print(f"Días por {RECURSOS_VITALES[index]}: {days_per_resource[index]}")
        survival_days = min(days_per_resource)
        limiting_resources = obtener_limitantes(days_per_resource, survival_days)
        print(f"Supervivencia estimada: {survival_days} días")
        print(f"Recurso(s) limitante(s): {', '.join(limiting_resources)}")
        result = RESULTADOS[STRANDED]
    return result


# Componente E: Reporte final
def obtener_puntos_actividad(fila):
    return fila[BIT_PUNTOS]


def ordenar_bitacora(bitacora):
    return sorted(bitacora, key=obtener_puntos_actividad, reverse=True)


def mostrar_reporte(mision, bitacora):
    print("=== REPORTE FINAL ===")
    print(f"Misión: {mision[MIS_NOMBRE]}")
    print(f"Destino: {mision[MIS_DESTINO]}")
    print(f"Resultado: {mision[MIS_RESULTADO]}")
    print(f"Puntos científicos: {mision[MIS_PUNTOS]}")
    print("Bitácora de exploración (de mayor a menor puntaje):")
    if len(bitacora) == 0:
        print("Sin actividades registradas.")
    else:
        for row in ordenar_bitacora(bitacora):
            print(f"#{row[BIT_NUMERO]} {row[BIT_ACTIVIDAD]} - {row[BIT_PUNTOS]} puntos")


def ejecutar_mision(numero):
    print("=== PLANIFICACIÓN ===")
    mission_name = input("Nombre de la misión: ")
    crew_members = int(input("Cantidad de tripulantes: "))
    mostrar_destinos()
    option = int(input("Seleccione un destino: "))
    activity_log = []
    # Las misiones no planificadas y no autorizadas también se registran.
    if option < 1 or option > len(DESTINOS):
        print("Opción de destino no válida. La misión no puede planificarse.")
        destination_name = "Ninguno"
        result = RESULTADOS[UNPLANNED]
    else:
        destination = DESTINOS[option - 1]
        destination_name = destination[DES_NOMBRE]
        travel_days = destination[DES_DIAS]
        resources = leer_recursos()
        required_resources = calcular_requeridos(travel_days, crew_members)
        mostrar_resumen(mission_name, destination_name, travel_days, crew_members, resources, required_resources)
        if autorizar_lanzamiento(resources, required_resources):
            print("Lanzamiento autorizado.")
            print("=== VIAJE DE IDA ===")
            resources = viajar_al_destino(resources, travel_days, crew_members)
            print(f"La nave llegó a {destination_name} en {travel_days} días.")
            mostrar_recursos(resources)
            activity_log = explorar(resources)
            mostrar_resumen_exploracion(activity_log, resources)
            result = regresar(resources, travel_days, crew_members)
        else:
            print("Lanzamiento no autorizado. La misión debe ser revisada.")
            result = RESULTADOS[UNAUTHORIZED]
    scientific_points = calcular_puntos(activity_log)
    mission = [numero, mission_name, destination_name, result, scientific_points]
    mostrar_reporte(mission, activity_log)
    return mission


# Componente F: Menú principal e historial
def mostrar_menu_principal():
    print("===== MISIÓN ÓRBITA =====")
    print("1. Planificar y ejecutar una misión\n"
          "2. Ver historial de misiones\n"
          "3. Salir")


def obtener_puntos_mision(mision):
    return mision[MIS_PUNTOS]


def ordenar_historial(historial):
    return sorted(historial, key=obtener_puntos_mision, reverse=True)


def linea_mision(mision):
    return (f"#{mision[MIS_NUMERO]} {mision[MIS_NOMBRE]} | {mision[MIS_DESTINO]} | "
            f"{mision[MIS_RESULTADO]} | {mision[MIS_PUNTOS]} puntos")


def mostrar_historial(historial):
    print("=== HISTORIAL DE MISIONES ===")
    if len(historial) == 0:
        print("No hay misiones registradas.")
    else:
        for mission in ordenar_historial(historial):
            print(linea_mision(mission))


def main():
    mission_history = []
    continue_choice = True
    while continue_choice:
        mostrar_menu_principal()
        option = int(input("Seleccione una opción: "))
        if option == 1:
            mission = ejecutar_mision(len(mission_history) + 1)
            mission_history.append(mission)
        elif option == 2:
            mostrar_historial(mission_history)
        elif option == 3:
            continue_choice = False
        else:
            print("Opción no válida.")
    print("Fin del sistema Misión Órbita.")


main()
