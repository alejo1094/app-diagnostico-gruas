# jaso_j5010_datos.py

INFO_MAQUINA = {
    "marca": "JASO",
    "modelo": "J5010 (Serie L - Pluma 20 a 50 m)",
    "serie": "SR1 (2000 kg) / SR2 (2500 kg)",
    "potencia": "25.1 kW (30.2 kW con VF)",
    "esquema": "Manual MF J5010 (Pendiente plano armario)",
}

PROTOCOLO_SEGURIDAD = [
    "Desconectar y bloquear el interruptor general de corte en carga antes de intervenir.",
    "Comprobar tensión de acometida (440–480 V / 60 Hz ±5%) y toma de tierra (≤ 10 Ω).",
    "Detener maniobras con viento superior a 70–72 km/h (20 m/s) y dejar grúa en veleta.",
    "No trabajar ni puentear limitadores (par, sobrecarga, altura, carro ni orientación).",
    "Antes de soldar en la estructura, desconectar positivo y negativo de la caja BPE LLD400M53L.",
]

COMPONENTES = {
    # Alimentación y protecciones
    "ACOM":   {"nombre": "Cuadro de acometida / Diferencial", "sistema": "Alimentación", "funcion": "Interruptor corte en carga, automático curva U/D y diferencial 300 mA (Clase A superinmunizado si lleva VF en elevación)."},
    "TIERRA": {"nombre": "Puesta a tierra independiente", "sistema": "Alimentación", "funcion": "Conexión a pica en redondo Ø16x70 de la estructura (resistencia recomendada ≤ 10 Ω)."},
    "TEL":    {"nombre": "Telemando / Manipuladores", "sistema": "Mando", "funcion": "Botonera o manipuladores (cable/radio). Incluye paro de emergencia, marcha, botón CR y habilitación de traslación."},
    "CR":     {"nombre": "Pulsador CR / Freno giro", "sistema": "Mando", "funcion": "En reposo actúa como freno de orientación; superando el límite superior anula fines de altura en lenta para cambio de reenvío."},
    # Elevación
    "ME":     {"nombre": "Motor de elevación (EC1846/1856 o EC2566/2580VF)", "sistema": "Elevación", "funcion": "Izado de carga: 15.8 kW (sin VF) o 22.0 kW (con VF) a 60 Hz. Velocidad lenta solo para aproximación."},
    "FE":     {"nombre": "Freno de elevación (Obeki / Letag)", "sistema": "Elevación", "funcion": "Entrehierro: 0.8–1.2 mm (Letag) / 0.8–1.6 mm (Obeki). Verificar longitud de muelle según código de motor."},
    # Giro / Orientación
    "MG":     {"nombre": "Motor de orientación (OG608VF / OCR 608 VFA)", "sistema": "Giro", "funcion": "Giro con variador de frecuencia: 4.8 kW a 60 Hz (0–0.8 rpm)."},
    "FG":     {"nombre": "Freno de giro (Obeki 157.61.001)", "sistema": "Giro", "funcion": "Entrehierro: 0.5–1.2 mm (muelle 22 mm). Incluye cable de puesta en veleta automática al recoger el carro."},
    "VELETA": {"nombre": "Sistema de puesta en veleta", "sistema": "Giro", "funcion": "Barra en carro acciona palanca y cable que libera el freno de giro al llevar el carro al tope trasero."},
    # Carro
    "MC":     {"nombre": "Motor traslación carro (TC360 / TC360VF)", "sistema": "Carro", "funcion": "Desplazamiento de carro: 2.2 kW (2 vel. 30/60 m/min) o 2.1 kW con VF a 60 Hz."},
    "FC":     {"nombre": "Freno de carro (Lafert / Obeki)", "sistema": "Carro", "funcion": "Entrehierro: 0.3–0.7 mm (Lafert) / 0.5–1.2 mm (Obeki)."},
    # Limitadores mecánicos / eléctricos
    "LIM_O":  {"nombre": "Limitador de orientación (vueltas)", "sistema": "Limitadores", "funcion": "Permite máximo 2 vueltas en cada sentido para proteger las mangueras."},
    "LIM_E":  {"nombre": "Limitador de recorrido de gancho", "sistema": "Limitadores", "funcion": "Corta subida ~1 m antes del carro y bajada antes de posar el gancho en el suelo."},
    "LIM_C":  {"nombre": "Limitador de traslación de carro", "sistema": "Limitadores", "funcion": "Levas 1-3 (Carro Adelante rápida/lenta) y Levas 2-4 (Carro Atrás rápida/lenta). Para antes de topes."},
    "LIM_M":  {"nombre": "Limitador de momento (vuelco)", "sistema": "Limitadores", "funcion": "Permite carga nominal P en punta (1000 kg a 50 m) y bloquea subida/carro adelante al +10% (1100 kg)."},
    "LIM_SR": {"nombre": "Limitador sobrecarga rápida (P2)", "sistema": "Limitadores", "funcion": "Corta velocidad rápida al +5% de 1100 kg (SR1) o 1300 kg (SR2). Con VF actúa solo en bajada."},
    "LIM_SL": {"nombre": "Limitador sobrecarga lenta (P3)", "sistema": "Limitadores", "funcion": "Corta elevación en media/lenta al +5% de 2000 kg (SR1) o 2500 kg (SR2)."},
    # Electrónica opcional (Indicador de carga y viento)
    "LLD400": {"nombre": "Caja electrónica BPE LLD400M53L", "sistema": "Electrónica", "funcion": "Procesa bulón de carga y potenciómetro de radio (24 Vdc). LEDs de fallo DM1 a DM9."},
    "GPDX1":  {"nombre": "Pantalla indicador de carga GPD-X1", "sistema": "Electrónica", "funcion": "Muestra carga, carga máx., radio, % alarma y códigos de error (PT1, SENSD, UZ, CAT, CRC). Clave calib.: +, DIAG, -, Enter."},
    "SAG105": {"nombre": "Anemómetro SAG-105 / WM44-P", "sistema": "Seguridad", "funcion": "Prealarma ámbar intermitente a 50 km/h y alarma roja continua a 70 km/h (48/115/230/400 Vac)."},
}

FALLAS = {
    "Disparo del diferencial de acometida al arrancar (grúa con VF)": {
        "tiempo": "10 - 25 min",
        "pasos": [
            {
                "pregunta": "¿El interruptor diferencial del cuadro de obra es de 300 mA y tipo Clase A 'superinmunizado' o retardado?",
                "si": "continuar",
                "no": "El filtro RFI del variador de frecuencia genera corrientes de fuga que disparan diferenciales estándar de 30 mA o clase AC. Instalar diferencial de 300 mA Clase A superinmunizado.",
            },
            {
                "pregunta": "¿La puesta a tierra de la estructura y del armario es independiente, firme y menor a 10 Ω?",
                "si": "continuar",
                "no": "Corregir toma de tierra en el punto Ø16x70 de la estructura y revisar conductor verde-amarillo de la acometida.",
            },
            {
                "pregunta": "¿Al desconectar los motores (elevación, giro, carro) el diferencial se mantiene armado?",
                "si": "Fuga a tierra real en uno de los motores o mangueras. Meguear cada motor y cable de potencia por separado para ubicar la derivación.",
                "no": "Posible falla interna en el filtro RFI del variador, transformador o humedad en el armario principal.",
            },
        ],
    },
    "Motor de elevación se detiene solo tras trabajar en lenta": {
        "tiempo": "15 - 30 min",
        "pasos": [
            {
                "pregunta": "¿El motor ha estado trabajando de forma continua en velocidad lenta (aproximación) y se siente caliente al tacto?",
                "si": "En la JASO J5010 la velocidad lenta es solo de aproximación, no de trabajo continuo. Esperar a que enfríe para que cierre la sonda térmica y corregir hábito de operación.",
                "no": "continuar",
            },
            {
                "pregunta": "¿La tensión de acometida en carga está dentro de ±5% del valor nominal (440–480 V / 60 Hz)?",
                "si": "continuar",
                "no": "Caída de tensión excesiva en acometida (revisar sección del cable: mín. 16–25 mm² a 50 m o 25–35 mm² a 100 m, o instalar autotransformador).",
            },
            {
                "pregunta": "¿El freno de elevación abre completamente (entrehierro 0.8–1.2 mm Letag / 0.8–1.6 mm Obeki) sin rozar?",
                "si": "Revisar ventilación forzada del motor de elevación, consumo con pinza amperimétrica y continuidad de la sonda térmica.",
                "no": "Freno arrastrando y recalentando el motor. Calibrar entrehierro, revisar longitud de muelle y tensión en electroimán de freno.",
            },
        ],
    },
    "No sube la carga ni avanza el carro (sí retrocede carro)": {
        "tiempo": "10 - 25 min",
        "pasos": [
            {
                "pregunta": "¿El peso suspendido y el alcance están por debajo del diagrama de cargas (máx. 1000 kg en punta a 50 m / 2000–2500 kg cerca de torre)?",
                "si": "continuar",
                "no": "Actuación normal del limitador de momento (corta al +10%) o sobrecarga (+5%). Recoger carro hacia la torre y bajar la carga.",
            },
            {
                "pregunta": "¿Si tiene pantalla GPD-X1, el LED rojo está apagado y la lectura de carga/radio coincide con la realidad?",
                "si": "continuar",
                "no": "El indicador BPE LLD400M53L está bloqueando por alarma o descalibración. Revisar códigos en GPD-X1 (PT1, SENSD, UZ, CAT) y recalibrar.",
            },
            {
                "pregunta": "¿Los microinterruptores del limitador de momento y el final de carrera delantero del carro (levas 1-3) están en reposo y dan continuidad?",
                "si": "Revisar relé/contactor asociado al lazo de momento en el armario eléctrico y cableado hacia el mando.",
                "no": "Limitador de momento descalibrado o micro de carro adelante pisado/averiado. Revisar balancín (engrasar cada 3 meses) y recalibrar con carga de prueba.",
            },
        ],
    },
    "No entra velocidad rápida en elevación (solo lenta/media)": {
        "tiempo": "15 - 30 min",
        "pasos": [
            {
                "pregunta": "¿La carga en gancho está por debajo del límite de velocidad rápida P2 (1100 kg en SR1 / 1300 kg en SR2)?",
                "si": "continuar",
                "no": "Comportamiento normal del limitador de sobrecarga rápida (salta al +5% de P2). Con cargas mayores solo permite velocidad media/lenta.",
            },
            {
                "pregunta": "¿El botón CR (cambio de reenvío) está suelto y sin quedarse trabado?",
                "si": "continuar",
                "no": "El botón CR pulsado limita la elevación únicamente a velocidad lenta. Revisar pulsador en el telemando/brazo izquierdo.",
            },
            {
                "pregunta": "¿El micro del limitador de sobrecarga rápida y las levas de pre-paro del limitador de altura están cerrados?",
                "si": "Revisar señal de 2ª/3ª velocidad desde el manipulador/botonera (botón 11 en botonera) y contactores/entradas del variador en armario.",
                "no": "Micro de sobrecarga rápida o pre-paro de altura desajustado/abierto. Comprobar continuidad y recalibrar.",
            },
        ],
    },
    "Giro bloqueado, frena mal o no queda en veleta": {
        "tiempo": "15 - 35 min",
        "pasos": [
            {
                "pregunta": "¿La grúa está dentro de su rango de 2 vueltas por sentido (no llegó al tope del limitador de orientación)?",
                "si": "continuar",
                "no": "Actuó el limitador de orientación (máx. 2 vueltas por lado). Girar en sentido contrario 2 vueltas para liberar mangueras.",
            },
            {
                "pregunta": "¿El entrehierro del freno de giro está en rango (0.5–1.2 mm en Obeki 157.61.001, muelle 22 mm) y el cable de desbloqueo de veleta corre libre?",
                "si": "continuar",
                "no": "Freno descalibrado o cable de veleta trabado/desajustado. Calibrar entrehierro y verificar la barra accionadora en el carro y el gancho de desbloqueo en punta de torre.",
            },
            {
                "pregunta": "¿El variador de frecuencia de giro (OG608VF / OCR 608 VFA) está libre de códigos de fallo y recibe señal del manipulador izquierdo?",
                "si": "Revisar nivel de aceite del reductor de orientación, engrase de corona (NLGI-2 EP) y bobinado del motor de giro.",
                "no": "Anotar código de error del variador de giro, verificar alimentación trifásica y señal de mando desde el manipulador izquierdo.",
            },
        ],
    },
    "Error en indicador de carga GPD-X1 / caja LLD400M53L (BPE)": {
        "tiempo": "15 - 35 min",
        "pasos": [
            {
                "pregunta": "¿La pantalla GPD-X1 enciende normalmente (sin mostrar 'BPE Waiting for connection') y en la tarjeta LLD400M53L solo están encendidos los LEDs rojos ALIM y DM9?",
                "si": "continuar",
                "no": "Revisar fuente 24 Vdc / 2 A (terminales FC1.A1 y B1), fusible de protección y cable RS-232 (conector AMP 3 polos J4) entre caja y pantalla.",
            },
            {
                "pregunta": "¿La pantalla está libre del error PT1 (o LED verde DM1 apagado)?",
                "si": "continuar",
                "no": "Error de potenciómetro de radio (2–10 kΩ). Revisar cableado en conector J9 (pin 1 señal, pin 2 +5 Vdc, pin 3 negativo), comprobar que no se rompió el potenciómetro en el F.C. de carro y verificar en tecla DIAG que L varíe entre 0 y 1000.",
            },
            {
                "pregunta": "¿La pantalla está libre de los errores SENSD / UZ (y LEDs verdes DM3 / DM6 apagados)?",
                "si": "continuar",
                "no": "Error de bulón de carga. Revisar conector FC2 (A1 rojo, A2 negro, B1 blanco, B2 amarillo). Pulsar DIAG y comprobar que 'modo común' (WWW WWW) esté entre 480 y 500; si sale UZ, recalibrar punto cero (llave + secuencia +, DIAG, -, Enter).",
            },
            {
                "pregunta": "¿La pantalla está libre de los errores CAT o CRC (y LEDs verdes DM7 / DM8 apagados)?",
                "si": "Si el error persiste, presionar DIAG para ver el 'Error byte' y verificar configuración de grúa (SR1/SR2 y longitud de pluma) en GPD-X1.",
                "no": "Si sale CAT (DM7): error de categoría 2 / relé de seguridad, chequear conexión FC1.A2. Si sale CRC (DM8): error interno de tarjeta LLD400M53L, requiere reemplazo o soporte BPE/JASO.",
            },
        ],
    },
}
