import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
import random
import time

# =========================
# PALABRAS DEL JUEGO
# =========================

palabras = {
    "fácil": {
        "casa": "house",
        "perro": "dog",
        "gato": "cat",
        "agua": "water",
        "sol": "sun",
        "libro": "book",
        "mesa": "table",
        "pan": "bread",
        "árbol": "tree",
        "puerta": "door",
        "escuela": "school",
        "amigo": "friend",
        "familia": "family",
        "zapato": "shoe",
        "pelota": "ball"
    },

    "medio": {
        "biblioteca": "library",
        "cumpleaños": "birthday",
        "mariposa": "butterfly",
        "desayuno": "breakfast",
        "montaña": "mountain",
        "hospital": "hospital",
        "aeropuerto": "airport",
        "película": "movie",
        "jardín": "garden",
        "cuchara": "spoon",
        "ventana": "window",
        "cocina": "kitchen",
        "escuchar": "listen",
        "viaje": "trip",
        "profesor": "teacher"
    },

    "difícil": {
        "responsabilidad": "responsibility",
        "conocimiento": "knowledge",
        "medioambiente": "environment",
        "desarrollador": "developer",
        "comportamiento": "behavior",
        "experiencia": "experience",
        "oportunidad": "opportunity",
        "pronunciación": "pronunciation",
        "investigación": "research",
        "extraordinario": "extraordinary",
        "independencia": "independence",
        "comunicación": "communication",
        "imaginación": "imagination",
        "tecnología": "technology",
        "personalidad": "personality"
    }
}


# =========================
# CONFIGURACIÓN
# =========================

sample_rate = 44100
rondas = 5


# =========================
# PRESENTACIÓN
# =========================

print("""
========================================
        🎤 HABLA CORRECTO 🎤
========================================

🇪🇸 Mira la palabra en español.
🇬🇧 Pronuncia su traducción en inglés.

🔥 ¡Conseguí una racha para ganar
más puntos!

========================================
""")


# =========================
# REPETIR PARTIDAS
# =========================

while True:

    # =========================
    # ELEGIR DIFICULTAD
    # =========================

    print("\n🎯 ELEGÍ UNA DIFICULTAD:")
    print("1️⃣ Fácil")
    print("2️⃣ Medio")
    print("3️⃣ Difícil")

    opcion = input("\n👉 Elegí 1, 2 o 3: ")

    if opcion == "1":
        dificultad = "fácil"

    elif opcion == "2":
        dificultad = "medio"

    elif opcion == "3":
        dificultad = "difícil"

    else:
        print("❌ Opción inválida. Se seleccionará Fácil.")
        dificultad = "fácil"


    # =========================
    # VARIABLES DE LA PARTIDA
    # =========================

    puntos = 0
    correctas = 0
    racha = 0
    mejor_racha = 0

    lista_palabras = list(palabras[dificultad].items())

    # Mezclamos las palabras
    random.shuffle(lista_palabras)


    # =========================
    # COMIENZA EL JUEGO
    # =========================

    for ronda in range(rondas):

        palabra_espanol, respuesta_correcta = lista_palabras[ronda]

        print("\n" + "=" * 45)
        print(f"🎮 RONDA {ronda + 1} / {rondas}")
        print("=" * 45)

        print(f"\n🇪🇸 PALABRA: {palabra_espanol.upper()}")
        print("🇬🇧 Decí la traducción en inglés.")

        print(f"🔥 Racha actual: {racha}")
        print(f"⭐ Puntos: {puntos}")

        print("\n🎤 Preparándote...")
        time.sleep(2)

        print("🔴 ¡HABLA AHORA!")


        # =========================
        # GRABAR VOZ
        # =========================

        duration = 4

        recording = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16"
        )

        sd.wait()

        wav.write("output.wav", sample_rate, recording)

        print("🛑 Grabación terminada.")
        print("🔎 Reconociendo tu respuesta...")


        # =========================
        # RECONOCER VOZ
        # =========================

        recognizer = sr.Recognizer()

        try:

            with sr.AudioFile("output.wav") as source:
                audio = recognizer.record(source)

            texto = recognizer.recognize_google(
                audio,
                language="en"
            )

            texto = texto.lower().strip()

            print(f"🗣️ Dijiste: {texto}")

        except sr.UnknownValueError:

            print("❌ No pude entender lo que dijiste.")
            texto = ""

        except sr.RequestError:

            print("❌ Error: no se pudo conectar con el servicio.")
            texto = ""


        # =========================
        # COMPARAR RESPUESTA
        # =========================

        if texto == respuesta_correcta:

            correctas += 1
            racha += 1

            # Guardar la mejor racha
            if racha > mejor_racha:
                mejor_racha = racha


            # =========================
            # SISTEMA DE PUNTOS
            # =========================

            if racha == 1:
                puntos_ganados = 10

            elif racha == 2:
                puntos_ganados = 15

            elif racha == 3:
                puntos_ganados = 20

            else:
                puntos_ganados = 25


            puntos += puntos_ganados

            print("\n✅ ¡CORRECTO!")

            if racha >= 2:
                print(f"🔥 ¡RACHA DE {racha}!")
                print(f"⭐ BONUS: +{puntos_ganados} puntos")

            else:
                print(f"⭐ +{puntos_ganados} puntos")


        else:

            print("\n❌ INCORRECTO")
            print(f"💡 La respuesta correcta era: {respuesta_correcta}")

            # Reiniciar racha
            if racha > 0:
                print(f"💥 Perdiste tu racha de {racha}.")

            racha = 0


        print(f"\n🏆 Puntos actuales: {puntos}")

        time.sleep(2)


    # =========================
    # RESULTADO FINAL
    # =========================

    print("\n")
    print("=" * 45)
    print("           🏁 FIN DEL JUEGO 🏁")
    print("=" * 45)

    print(f"\n⭐ Puntaje final: {puntos}")
    print(f"✅ Respuestas correctas: {correctas}/{rondas}")
    print(f"🔥 Mejor racha: {mejor_racha}")

    porcentaje = (correctas / rondas) * 100

    print(f"📊 Porcentaje: {porcentaje:.0f}%")


    # =========================
    # TÍTULO FINAL
    # =========================

    if porcentaje == 100:
        print("\n🏆 ¡MAESTRO DEL INGLÉS!")
        print("🔥 ¡No cometiste ningún error!")

    elif porcentaje >= 80:
        print("\n🥇 ¡EXCELENTE!")
        print("🔥 Tenés una muy buena pronunciación.")

    elif porcentaje >= 60:
        print("\n🥈 ¡MUY BIEN!")
        print("👏 Seguí practicando para mejorar.")

    elif porcentaje >= 40:
        print("\n🥉 ¡BUEN INTENTO!")
        print("💪 Podés mejorar con más práctica.")

    else:
        print("\n📚 ¡A SEGUIR PRACTICANDO!")
        print("💪 No te rindas, vas a mejorar.")


    # =========================
    # ¿SEGUIR JUGANDO?
    # =========================

    while True:

        seguir = input(
            "\n🎮 ¿Querés seguir jugando? (s/n): "
        ).lower().strip()

        if seguir == "s":

            print("\n🔄 ¡Perfecto!")
            print("🎯 Volvamos a elegir la dificultad...")
            time.sleep(1)

            break

        elif seguir == "n":

            print("\n========================================")
            print("👋 ¡GRACIAS POR JUGAR!")
            print("🎤 HABLA CORRECTO")
            print("🇬🇧 ¡Seguí practicando inglés!")
            print("========================================")

            exit()

        else:

            print("❌ Opción inválida.")
            print("👉 Escribí 's' para seguir o 'n' para salir.")