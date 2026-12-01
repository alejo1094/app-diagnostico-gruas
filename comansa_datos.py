# comansa_datos.py

INFO_MAQUINA = {
    "marca": "Comansa",
    "modelo": "5LC5010 (Familia 5LC35/40/45/5010)",
    "potencia": "18 kW – 3 velocidades",
    "alimentacion": "460–480 V, 60 Hz, trifásica (Mando: 48 V)",
    "esquema": "1407P00756 (23 hojas)",
    "serie": "13776 (10/2005)",
}

PROTOCOLO_SEGURIDAD = [
    "Cortar y bloquear (LOTO) el interruptor general (SG) antes de intervenir.",
    "Comprobar ausencia de tensión con multímetro calibrado antes de tocar.",
    "Inspección visual previa: olor a quemado, bornas flojas o marcas de arco.",
    "PROHIBIDO puentear limitadores (LS/LB, LC/LM, LCA/LCT) en operación normal.",
    "Trabajo en altura siempre con arnés conectado a puntos autorizados.",
]

COMPONENTES = {
    # Alimentación y seguridad
    "SG":    {"nombre": "Interruptor general", "sistema": "Alimentación", "funcion": "Habilita o corta toda la alimentación principal de la grúa."},
    "G":     {"nombre": "Contactor general", "sistema": "Alimentación", "funcion": "Energiza la maniobra tras validar fases (RCF), paros (RSM) y joysticks en cero."},
    "T1":    {"nombre": "Transformador de maniobra", "sistema": "Alimentación", "funcion": "Reduce la tensión peligrosa a 48 V seguros para los mandos."},
    "T2":    {"nombre": "Transformador auxiliar", "sistema": "Alimentación", "funcion": "Alimentación de circuitos auxiliares de control."},
    "RCF":   {"nombre": "Relé control de fases", "sistema": "Alimentación", "funcion": "Verifica presencia y secuencia de las 3 fases para evitar giro invertido."},
    "RSM":   {"nombre": "Relé de seguridad de paros", "sistema": "Alimentación", "funcion": "Comprueba que ninguna seta de paro (telemando, armario, carro) esté pulsada."},
    "TEL":   {"nombre": "Telemando (joystick)", "sistema": "Mando", "funcion": "Envía órdenes de maniobra en baja tensión (48 V) al armario eléctrico."},
    # Elevación
    "ME":    {"nombre": "Motor de elevación", "sistema": "Elevación", "funcion": "Motor principal de izado (18 kW, 3 velocidades escalonadas por temporizador)."},
    "FE":    {"nombre": "Contactor freno elevación", "sistema": "Elevación", "funcion": "Libera el freno electromagnético cuando entra una velocidad."},
    "MTE":   {"nombre": "Magnetotérmico motor elevación", "sistema": "Elevación", "funcion": "Protección contra sobrecarga del motor de elevación (Ajuste: 45 A)."},
    "MTFE":  {"nombre": "Magnetotérmico freno elevación", "sistema": "Elevación", "funcion": "Protección del circuito de freno de elevación (Ajuste: 2 A)."},
    "STE":   {"nombre": "Sonda térmica motor elevación", "sistema": "Elevación", "funcion": "Bloquea velocidades si el motor de elevación se sobrecalienta."},
    "S":     {"nombre": "Contactor elevación subir", "sistema": "Elevación", "funcion": "Activa el sentido de subida del gancho."},
    "B":     {"nombre": "Contactor elevación bajar", "sistema": "Elevación", "funcion": "Activa el sentido de bajada del gancho."},
    "PV":    {"nombre": "Contactor elevación 1a velocidad", "sistema": "Elevación", "funcion": "Activa 1ª velocidad (lenta / precisión)."},
    "L":     {"nombre": "Contactor elevación 2a velocidad", "sistema": "Elevación", "funcion": "Activa 2ª velocidad (intermedia)."},
    "R":     {"nombre": "Contactor elevación 3a velocidad", "sistema": "Elevación", "funcion": "Activa 3ª velocidad (rápida, restringida por LR/LR1 cerca del límite)."},
    # Giro
    "MG":    {"nombre": "Motor de giro", "sistema": "Giro", "funcion": "Orienta la pluma a izquierda o derecha (2 velocidades reguladas + veleta)."},
    "GI":    {"nombre": "Contactor giro izquierda", "sistema": "Giro", "funcion": "Activa rotación de la pluma a la izquierda."},
    "GD":    {"nombre": "Contactor giro derecha", "sistema": "Giro", "funcion": "Activa rotación de la pluma a la derecha."},
    "DG":    {"nombre": "Contactor de defecto de giro", "sistema": "Giro", "funcion": "Corta el mando de giro si salta la sonda STG o algún térmico."},
    "MTG":   {"nombre": "Magnetotérmico motor giro", "sistema": "Giro", "funcion": "Protección por sobrecarga del motor de giro (Ajuste: 32 A)."},
    "MTFG":  {"nombre": "Magnetotérmico freno giro", "sistema": "Giro", "funcion": "Protección del freno de giro (Ajuste: 1.3 A)."},
    "STG":   {"nombre": "Sonda térmica motor giro", "sistema": "Giro", "funcion": "Corta el mando de giro por alta temperatura del motor."},
    "BCR30": {"nombre": "Tarjeta control motor giro", "sistema": "Giro", "funcion": "Módulo electrónico que regula rampas de velocidad y frenada (P1, P2, P3, P4)."},
    "BPR10": {"nombre": "Bloque potencia motor giro", "sistema": "Giro", "funcion": "Regula tensión de potencia al motor de giro (1ª vel: 360 Vac)."},
    # Carro
    "MC":    {"nombre": "Motor del carro", "sistema": "Carro", "funcion": "Desplaza el carro por la pluma (2 velocidades)."},
    "MTC":   {"nombre": "Magnetotérmico motor carro", "sistema": "Carro", "funcion": "Protección por sobrecarga del motor del carro (Ajuste: 6.3 A)."},
    "CAD":   {"nombre": "Contactor carro adelante", "sistema": "Carro", "funcion": "Avance hacia la punta (se bloquea si hay sobrecarga o momento máx)."},
    "CAT":   {"nombre": "Contactor carro atrás", "sistema": "Carro", "funcion": "Retroceso hacia la torre (siempre permitido por seguridad)."},
    # Limitadores
    "LS":    {"nombre": "Limitador elevación subir", "sistema": "Limitadores", "funcion": "Final de carrera superior del gancho."},
    "LB":    {"nombre": "Limitador elevación bajar", "sistema": "Limitadores", "funcion": "Final de carrera inferior del gancho."},
    "LC":    {"nombre": "Limitador carga máxima", "sistema": "Limitadores", "funcion": "Impide izar cargas superiores a la capacidad nominal."},
    "LM":    {"nombre": "Limitador momento máximo", "sistema": "Limitadores", "funcion": "Bloquea elevación y avance del carro ante momento excesivo."},
    "LM2":   {"nombre": "Limitador precaución 90%", "sistema": "Limitadores", "funcion": "Activa sirena y quita 2ª velocidad del carro (cambia solo con carro parado)."},
    "LCA":   {"nombre": "Final de carrera carro adelante", "sistema": "Limitadores", "funcion": "Detiene el carro al llegar al extremo de la pluma."},
    "LCT":   {"nombre": "Final de carrera carro atrás", "sistema": "Limitadores", "funcion": "Detiene el carro al llegar a la base de la pluma."},
}

FALLAS = {
    "La grúa no arranca (no entra contactor general G)": {
        "tiempo": "5 – 15 min",
        "pasos": [
            {
                "pregunta": "¿Están liberadas TODAS las setas de paro (telemando, armario y caja de carro) y los joysticks en posición cero?",
                "si": "continuar",
                "no": "Cadena de seguridad abierta. Destraba las setas de paro, centra los joysticks y verifica el relé RSM.",
            },
            {
                "pregunta": "¿El relé de control de fases (RCF) marca secuencia correcta (sin fallo)?",
                "si": "continuar",
                "no": "Fase ausente o invertida en la acometida (460–480 V). Revisa fusibles generales o invierte dos fases.",
            },
            {
                "pregunta": "¿Mides 48 V en la salida del transformador de maniobra (T1/T2)?",
                "si": "Revisa bobina o contactos auxiliares del contactor general (G) y el circuito del pulsador de marcha.",
                "no": "Fallo en transformador T1/T2 o protección primaria disparada.",
            },
        ],
    },
    "No gira (elevación y carro funcionan)": {
        "tiempo": "10 – 20 min",
        "pasos": [
            {
                "pregunta": "¿Están cerrados (sin disparar) los térmicos MTG (32 A), MTFG (1.3 A), MT3 y MT4?",
                "si": "continuar",
                "no": "Térmico de giro disparado. Mide consumo del motor/freno, aprieta bornas y rearma.",
            },
            {
                "pregunta": "¿La sonda térmica del motor de giro (STG) tiene continuidad?",
                "si": "Verifica el contactor de defecto (DG), bobinas de GI/GD y señales de salida en la tarjeta BCR30.",
                "no": "Motor de giro sobrecalentado o sonda STG abierta. Deja enfriar el motor o reemplaza la sonda.",
            },
        ],
    },
    "Giro frena tarde, a golpes o arranca muy brusco": {
        "tiempo": "20 – 40 min",
        "pasos": [
            {
                "pregunta": "¿El entrehierro del freno de giro está entre 0.7 y 1.2 mm y la pastilla tiene desgaste ≤ 1.5 mm?",
                "si": "continuar",
                "no": "Desgaste mecánico en freno de giro. Calibra el entrehierro o sustituye el disco de freno.",
            },
            {
                "pregunta": "¿Los ajustes de BCR30 (P1=9V, P2=2V, P3=9V, P4=12s) y BPR10 (360 Vac) están en valor?",
                "si": "Revisa el freno electromagnético ralentizador y el cableado hacia el bloque de potencia BPR10.",
                "no": "Desajuste electrónico. Calibra P3/P4 para suavizar frenada o ajusta BPR10 (hasta 375 Vac en caliente para arranque suave).",
            },
        ],
    },
    "No eleva (no sube ni baja)": {
        "tiempo": "15 – 30 min",
        "pasos": [
            {
                "pregunta": "¿Están activos (sin disparar) MTE (45 A), MTFE (2 A) y la sonda térmica STE?",
                "si": "continuar",
                "no": "Protección térmica disparada en elevación. Revisa temperatura del motor, consumo de corriente y apriete de bornas.",
            },
            {
                "pregunta": "¿Los finales de carrera (LS/LB) y limitadores de carga/momento (LC/LM) están en reposo?",
                "si": "Comprueba si el contactor de freno (FE) entra al dar orden en S o B, y revisa los contactores/temporizadores de velocidad (PV, L, R).",
                "no": "Final de carrera alcanzado o sobrecarga activa. Verifica el peso de la carga y el retorno mecánico de levas LS/LB.",
            },
        ],
    },
    "No mueve el carro (o no avanza hacia la punta)": {
        "tiempo": "10 – 20 min",
        "pasos": [
            {
                "pregunta": "¿El carro retrocede hacia la torre (CAT), pero NO avanza hacia la punta (CAD)?",
                "si": "Actuación de seguridad por momento máximo (CM/CM1) o final de carrera delantero (LCA). Recoge carga o revisa limitador.",
                "no": "continuar",
            },
            {
                "pregunta": "¿El térmico MTC (6.3 A) está cerrado y los finales LCA/LCT en reposo?",
                "si": "Revisa bobinas de CAD/CAT, freno electromagnético del carro (entrehierro 0.7–1.2 mm) y cableado del telemando.",
                "no": "Térmico MTC disparado o final de carrera bloqueado. Mide consumo del motor y lubrica retorno de limitadores.",
            },
        ],
    },
    "Contactores vibran / zumban o térmico salta repetidamente": {
        "tiempo": "10 – 25 min",
        "pasos": [
            {
                "pregunta": "¿El problema es un zumbido o vibración en la bobina de un contactor?",
                "si": "Tensión de mando baja (< 48 V) o núcleo/bobina del contactor sucio o deteriorado. Mide voltaje en A1-A2.",
                "no": "Si salta un térmico repetidamente: revisa borna floja (recalentamiento), sobrecarga real o aislamiento del motor.",
            },
        ],
    },
}