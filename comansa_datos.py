# comansa_datos.py

INFO_MAQUINA = {
    "marca": "Comansa",
    "modelo": "5LC5010 (Familia 5LC35/40/45/5010)",
    "serie": "13776 (10/2005)",
    "potencia": "18 kW",
    "esquema": "1407P00756",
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
                "Gira y suena feo el motor de giro": {
        "tiempo": "20 - 45 min",
        "pasos": [
            {
                "pregunta": "¿El freno de giro abre completamente al dar marcha (entrehierro entre 0.7 y 1.2 mm, sin rozar el disco)?",
                "si": "continuar",
                "no": "Freno arrastrando. Calibrar entrehierro (0.7 - 1.2 mm), verificar tensión DC de salida del rectificador de freno y revisar desgaste de pastilla (máx. 1.5 mm).",
            },
            {
                "pregunta": "¿Llegan las 3 fases equilibradas (460-480 V) a los bornes del motor de giro y sin caída brusca de tensión?",
                "si": "continuar",
                "no": "Motor trabajando en dos fases (zumbido fuerte y calentamiento). Revisar contactos principales del contactor de giro, bornera del motor y módulo BPR10 (360-375 Vac en 1ª vel.).",
            },
            {
                "pregunta": "¿El consumo de corriente en las 3 fases está parejo y por debajo del ajuste de MTG (32 A)?",
                "si": "continuar",
                "no": "Sobrecarga o problema en el estator/rotor. Desacoplar o aislar el motor, medir resistencia de bobinados y meguear aislamiento a tierra.",
            },
            {
                "pregunta": "¿El nivel de aceite del reductor de giro, el piñón y el dentado de la corona están lubricados y sin holgura excesiva?",
                "si": "Ruido mecánico interno en el motor. Revisar rodamientos del motor de giro, ventilador rozando la carcasa o acoplamiento motor-reductor.",
                "no": "Falla mecánica en transmisión. Completar/cambiar aceite del reductor, engrasar corona de giro y revisar dientes del piñón o rodamientos del reductor.",
            },
        ],
    },

    "Gira y se frena al instante": {
        "tiempo": "20 - 40 min",
        "pasos": [
            {
                "pregunta": "¿El guardamotor de freno de giro (MTFG, 1.3 A) y el de motor de giro (MTG, 32 A) permanecen armados sin dispararse?",
                "si": "continuar",
                "no": "Disparo de protección al arranque. Revisar corto en bobina de freno/rectificador (si salta MTFG) o sobrecarga en motor/fases (si salta MTG).",
            },
            {
                "pregunta": "¿El tiempo de retardo de freno P4 en el modulador BCR30 está ajustado correctamente (~12 s) y la señal de frenada P3 en 9 Vdc?",
                "si": "continuar",
                "no": "El freno cae de golpe por desajuste del modulador. Recalibrar potenciómetros P3 (9 Vdc) y P4 (12 s) en BCR30 y verificar estado de la tarjeta.",
            },
            {
                "pregunta": "¿La bobina del freno de giro mantiene tensión DC constante durante todo el movimiento (sin caerse al segundo)?",
                "si": "continuar",
                "no": "Pérdida intermitente de tensión en freno. Revisar rectificador de freno, contacto auxiliar que alimenta el freno y falsos contactos en bornera.",
            },
            {
                "pregunta": "¿El limitador de giro (fin de carrera de vueltas) y la señal de mando 48 V desde el manipulador se mantienen estables?",
                "si": "Posible falla térmica/interna en BCR30 o contactor de giro abriéndose por caída de tensión en mando 48 V. Medir 48 V en bobina del contactor durante el arranque.",
                "no": "Corte por mando o fin de carrera. Revisar levas del limitador de giro, cableado del manipulador/botonera y contactos flojos en circuito de 48 V.",
            },
        ],
    },

    "La grúa no le entra 2ª velocidad en giro (todo lo demás funciona)": {
        "tiempo": "15 - 30 min",
        "pasos": [
            {
                "pregunta": "¿Al llevar el manipulador/botonera a 2ª velocidad, sale la señal de 48 V hacia el armario de giro?",
                "si": "continuar",
                "no": "Falla en el mando de 2ª velocidad. Revisar contacto de 2ª velocidad en el manipulador/botonera, receptor de telemando o hilo cortado en cable de mando.",
            },
            {
                "pregunta": "¿El relé o contactor auxiliar de 2ª velocidad de giro se activa al recibir la señal de 48 V?",
                "si": "continuar",
                "no": "Bobina quemada, enclavamiento eléctrico abierto o contacto auxiliar sucio en el circuito de 2ª velocidad. Medir 48 V en la bobina y revisar contactos NC en serie.",
            },
            {
                "pregunta": "¿El potenciómetro P2 (Vel. 2) del modulador BCR30 entrega la referencia correcta (~2 Vdc) al pasar a 2ª velocidad?",
                "si": "continuar",
                "no": "Desajuste o falla en módulo BCR30. Verificar alimentación de la tarjeta, recalibrar P2 (~2 Vdc) y comprobar continuidad entre el relé de 2ª vel. y la entrada del BCR30.",
            },
            {
                "pregunta": "¿El módulo de potencia BPR10 / contactor de 2ª velocidad entrega tensión plena al motor al activar la 2ª marcha?",
                "si": "Revisar si existe temporizador de paso 1ª→2ª velocidad desajustado o si el viento/freno está reteniendo el giro en carga.",
                "no": "Falla en etapa de potencia de 2ª velocidad. Revisar contactor de puenteo/2ª vel., tiristores del BPR10 y borneras de potencia.",
            },
        ],
    },

    "La grúa no tiene 2ª y 3ª velocidad en elevación": {
        "tiempo": "20 - 40 min",
        "pasos": [
            {
                "pregunta": "¿El limitador de carga media (reducción de velocidad / sobrecarga parcial) está cerrado en reposo (sin peso en el gancho)?",
                "si": "continuar",
                "no": "Limitador de carga activado o descalibrado (bloquea 2ª y 3ª velocidad por seguridad). Revisar microinterruptor de carga media, cableado y calibración.",
            },
            {
                "pregunta": "¿El fin de carrera de altura (pre-paro / ralentización superior e inferior) tiene sus contactos de velocidad rápida cerrados?",
                "si": "continuar",
                "no": "Micro de ralentización de altura pisado, desajustado o abierto. Revisar caja de fin de carrera de elevación y continuidad de sus contactos.",
            },
            {
                "pregunta": "¿Llega la señal de 48 V desde el manipulador/telemando al accionar los puntos de 2ª y 3ª velocidad?",
                "si": "continuar",
                "no": "Falla en el manipulador, botonera o relés de salida del receptor de radio. Verificar contactos de 2ª y 3ª marcha en el puesto de mando.",
            },
            {
                "pregunta": "¿Los temporizadores de aceleración (paso de 1ª→2ª y 2ª→3ª) y los contactores de velocidad rápida cierran correctamente?",
                "si": "Revisar estado de los devanados de alta velocidad del motor de elevación (motor de polos conmutables) y resistencia de cada bobinado.",
                "no": "Temporizador de aceleración dañado o bobina/enclavamiento de contactores de 2ª y 3ª abierto. Verificar alimentación 48 V en temporizador y contactos auxiliares.",
            },
        ],
    },

    "Disparo de guardamotor de giro (MTG)": {
        "tiempo": "20 - 40 min",
        "pasos": [
            {
                "pregunta": "¿El ajuste de corriente de MTG está calibrado en 32 A y el guardamotor rearma mecánicamente sin disparar en vacío?",
                "si": "continuar",
                "no": "MTG descalibrado o dañado internamente. Ajustar dial a 32 A; si dispara al instante sin motor conectado, reemplazar guardamotor MTG.",
            },
            {
                "pregunta": "¿El freno de giro libera completamente al dar marcha (entrehierro 0.7 - 1.2 mm) sin frenar el motor?",
                "si": "continuar",
                "no": "Motor forzado contra freno cerrado. Revisar MTFG (1.3 A), rectificador, bobina de freno y calibración de entrehierro.",
            },
            {
                "pregunta": "¿Las 3 fases en salida de MTG y contactor de giro tienen tensión equilibrada (460-480 V) y bornes bien apretados?",
                "si": "continuar",
                "no": "Falta de una fase o borna recalentada (dispara térmico por sobrecorriente en las otras dos fases). Reapretar borneras y revisar contactos del contactor.",
            },
            {
                "pregunta": "¿Al desconectar el motor y meguearlo, el aislamiento a tierra es correcto (> 5 MΩ) y la resistencia entre fases está equilibrada?",
                "si": "Revisar sobrecarga mecánica (viento excesivo, corona trabada o reductor frenado) y verificar corriente real con pinza amperimétrica durante el giro.",
                "no": "Falla en el cable de potencia o motor de giro a tierra/en corto. Desconectar en caja de bornes del motor para separar si el fallo está en el cable o en el bobinado.",
            },
        ],
    },

    "Disparo de guardamotor de elevación (MTE)": {
        "tiempo": "20 - 45 min",
        "pasos": [
            {
                "pregunta": "¿El dial de MTE está ajustado en 45 A y las 3 fases de entrada tienen 460-480 V estables?",
                "si": "continuar",
                "no": "Ajustar MTE a 45 A o corregir caída/falta de fase en acometida y contactor general.",
            },
            {
                "pregunta": "¿El freno de elevación abre al instante de dar marcha (MTFE armado en 2.0 A y entrehierro entre 0.3 y 1.0 mm)?",
                "si": "continuar",
                "no": "El motor arranca contra el freno cerrado y dispara MTE por pico de corriente. Revisar MTFE, rectificador, bobina y entrehierro del freno de elevación.",
            },
            {
                "pregunta": "¿Los contactores de elevación (subida/bajada y velocidades) tienen sus contactos limpios y sin pegarse entre sí?",
                "si": "continuar",
                "no": "Contacto quemado (deja el motor en 2 fases) o enclavamiento fallando (cortocircuito entre velocidades). Inspeccionar y reemplazar contactor dañado.",
            },
            {
                "pregunta": "¿El aislamiento del motor de elevación a tierra (> 5 MΩ) y la resistencia entre fases de cada velocidad son correctos?",
                "si": "Medir corriente con pinza en las 3 velocidades y revisar ventilación forzada, sobrecarga de gancho o trabamiento mecánico en tambor/reductor.",
                "no": "Motor de elevación o cable de potencia con bobinado derivado a tierra o en corto. Aislar motor en bornera para confirmar y retirar a bobinado/cambio.",
            },
        ],
    },

    "Disparo de guardamotor de carro (MTC)": {
        "tiempo": "15 - 35 min",
        "pasos": [
            {
                "pregunta": "¿El ajuste de MTC está en 6.3 A y el freno del carro abre correctamente (entrehierro entre 0.7 y 1.2 mm)?",
                "si": "continuar",
                "no": "Ajustar MTC a 6.3 A o liberar/calibrar el freno de carro (revisar rectificador, bobina y entrehierro 0.7 - 1.2 mm).",
            },
            {
                "pregunta": "¿El carro rueda libre sobre la pluma sin rodillos trabados, cable de carro enredado ni golpes en el carril?",
                "si": "continuar",
                "no": "Sobrecarga mecánica en pluma. Revisar rodillos de carro, poleas de reenvío, tensión del cable de carro y limpieza del camino de rodadura.",
            },
            {
                "pregunta": "¿Llegan las 3 fases (460-480 V) equilibradas desde los contactores de adelante/atrás hasta el motor de carro?",
                "si": "continuar",
                "no": "Falta de fase por contactor fogueado o cable de carro fracturado por fatiga. Revisar contactos de potencia y continuidad del cable.",
            },
            {
                "pregunta": "¿El motor de carro tiene buen aislamiento a tierra (> 5 MΩ) y resistencia equilibrada entre fases?",
                "si": "Medir consumo real con pinza (debe estar por debajo de 6.3 A) y verificar si el propio guardamotor MTC está fatigado y dispara por debajo de su rango.",
                "no": "Bobinado de motor de carro o cable de alimentación a tierra/en corto. Desconectar en bornera del motor para localizar la falla exacta.",
            },
        ],
    },

    "Disparo de guardamotor de frenos (MTFE / MTFG)": {
        "tiempo": "15 - 30 min",
        "pasos": [
            {
                "pregunta": "¿El ajuste del guardamotor corresponde al valor del plano (MTFE = 2.0 A para elevación / MTFG = 1.3 A para giro)?",
                "si": "continuar",
                "no": "Guardamotor mal calibrado. Ajustar al valor nominal exacto del esquema (MTFE 2.0 A / MTFG 1.3 A) y probar de nuevo.",
            },
            {
                "pregunta": "¿Al desconectar la salida hacia la bobina del freno y dar marcha, el guardamotor permanece armado (sin dispararse)?",
                "si": "continuar",
                "no": "Cortocircuito aguas arriba de la bobina: revisar puente rectificador del freno (diodos en corto), cableado desde el armario hasta el freno o contactor de freno.",
            },
            {
                "pregunta": "¿La bobina del freno tiene buen aislamiento a tierra (> 5 MΩ) y resistencia óhmica dentro de rango (sin espiras en corto)?",
                "si": "continuar",
                "no": "Bobina de freno quemada o derivada a tierra (falla muy frecuente en MTFE/MTFG). Reemplazar bobina o electroimán de freno y revisar el rectificador antes de energizar.",
            },
            {
                "pregunta": "¿La tensión de salida DC del rectificador y el entrehierro del freno están dentro de tolerancia (Elevación 0.3-1.0 mm / Giro 0.7-1.2 mm)?",
                "si": "Verificar si el guardamotor dispara por picos repetitivos de maniobra o contactos flojos en bornera; si persiste en corriente normal, sustituir el guardamotor.",
                "no": "Un rectificador dañado o un entrehierro abierto hace que la bobina sobreconsuma corriente y se caliente. Cambiar rectificador y recalibrar entrehierro.",
                "Carro lento / no entra 2ª velocidad": {
        "tiempo": "15 - 35 min",
        "pasos": [
            {
                "pregunta": "¿Los micros de ralentización (pre-paro) del fin de carrera de carro (adelante y atrás) están cerrados y las levas bien posicionadas?",
                "si": "continuar",
                "no": "Fin de carrera de ralentización de carro activado, desajustado o con micro abierto (fuerza al carro a trabajar solo en 1ª velocidad). Revisar caja de fin de carrera de carro y continuidad de sus contactos.",
            },
            {
                "pregunta": "¿El limitador de momento / carga permite velocidad rápida de carro (sin sobrecarga ni micro de reducción activado)?",
                "si": "continuar",
                "no": "Reducción activa por momento o descalibración del limitador. Verificar carga suspendida, alcance del carro y estado del microinterruptor correspondiente.",
            },
            {
                "pregunta": "¿Al llevar el manipulador/telemando al 2º punto de carro llegan 48 V al armario para activar la 2ª velocidad?",
                "si": "continuar",
                "no": "Falla en el mando de 2ª velocidad. Revisar contacto del 2º punto en manipulador/botonera, relé de salida del receptor de radio o hilo cortado en la manguera de mando.",
            },
            {
                "pregunta": "¿El contactor de 2ª velocidad de carro cierra correctamente y entrega las 3 fases (460-480 V) hacia el motor?",
                "si": "continuar",
                "no": "Bobina de contactor quemada, enclavamiento eléctrico/mecánico trabado o contactos principales fogueados. Medir 48 V en bobina y revisar contactos NC de enclavamiento con 1ª velocidad.",
            },
            {
                "pregunta": "¿El devanado de alta velocidad del motor de carro tiene resistencia equilibrada entre fases y el freno abre sin rozar (entrehierro 0.7 - 1.2 mm)?",
                "si": "Revisar consumo con pinza amperimétrica (referencia MTC: 6.3 A) y comprobar si hay arrastre mecánico en rodillos, poleas o cable del carro.",
                "no": "Falla en bobinado de velocidad rápida del motor de carro o freno arrastrando. Medir resistencia/aislamiento del motor en bornera y calibrar entrehierro del freno (0.7 - 1.2 mm).",
            },
        ],
    },

    "Falla general de mando 48 V (no arma contactor general)": {
        "tiempo": "15 - 35 min",
        "pasos": [
            {
                "pregunta": "¿Llegan las 3 fases equilibradas (460-480 V / 60 Hz) a la entrada del armario y el relé de falta/secuencia de fase está armado?",
                "si": "continuar",
                "no": "Problema en acometida o secuencia de fases. Medir tensión fase-fase en interruptor general; si hay fases invertidas o caída de una fase, corregir acometida antes de continuar.",
            },
            {
                "pregunta": "¿El transformador de mando entrega 48 V en su secundario y los fusibles/protección del circuito de mando están buenos?",
                "si": "continuar",
                "no": "Sin alimentación de mando. Revisar fusibles del primario (460-480 V) y secundario (48 V) del transformador; si el fusible vuelve a fundirse al reponerlo, desconectar salidas de 48 V una a una para localizar el cortocircuito.",
            },
            {
                "pregunta": "¿Todas las setas de parada de emergencia (cabina, base/torre y botonera/telemando) están desenclavadas y dan continuidad en serie?",
                "si": "continuar",
                "no": "Cadena de emergencia abierta. Liberar setas de paro y comprobar continuidad punto por punto hasta ubicar el pulsador dañado o cable cortado.",
            },
            {
                "pregunta": "¿Los contactos auxiliares de seguridad en serie (guardamotores, relé de fase y fines de carrera generales) dejan pasar los 48 V hasta el pulsador de Marcha/Rearme?",
                "si": "continuar",
                "no": "Alguna protección mantiene abierto el lazo de seguridad. Revisar contactos auxiliares NC/NO de guardamotores (MTE, MTG, MTC, MTFE, MTFG) y salidas del relé de fase.",
            },
            {
                "pregunta": "¿Al pulsar Marcha/Rearme llegan 48 V a la bobina del contactor general y este queda enclavado al soltar el pulsador?",
                "si": "El circuito de mando 48 V está operativo. Si aun así no responde ningún movimiento, revisar alimentación de mando hacia el manipulador/receptor de telemando y el contacto de hombre muerto/habilitación.",
                "no": "Si llegan 48 V y no cierra: bobina del contactor general abierta o mecanismo trabado. Si cierra solo mientras se mantiene pulsado y cae al soltar: falla en el contacto auxiliar de autoenclavamiento (retención) del contactor general.",
            },
        ],
    },
            },
        ],
    },
            },
        ],
    },
}
