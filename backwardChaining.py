class MotorInferencia:
    def __init__(self):
        # Base de Conocimiento
        self.reglas = [
            {"nombre": "Regla 1 (Gripe)", "sintomas": ["Fiebre", "Dolores_Cuerpo", "Tos_Seca"], "enfermedad": "Gripe"},
            {"nombre": "Regla 2 (Gripe Variante)", "sintomas": ["Fiebre", "Dolor_Cabeza_Fuerte", "Fatiga_Extrema"],
             "enfermedad": "Gripe"},
            {"nombre": "Regla 3 (Resfriado)", "sintomas": ["Estornudos", "Secrecion_Nasal", "Garganta_Irritada"],
             "enfermedad": "Resfriado"},
            {"nombre": "Regla 4 (Resfriado Leve)", "sintomas": ["Congestion_Nasal", "Dolor_Garganta_Leve"],
             "enfermedad": "Resfriado"},
            {"nombre": "Regla 5 (Alergia)", "sintomas": ["Estornudos", "Picazon_Ojos", "Secrecion_Nasal_Transparente"],
             "enfermedad": "Alergia"},
            {"nombre": "Regla 6 (Alergia con Congestión)",
             "sintomas": ["Congestion_Nasal", "Picazon_Ojos", "Expuesto_A_Alergeno"], "enfermedad": "Alergia"}
        ]

        # Metas Iniciales a Probar
        self.metas = ["Gripe", "Resfriado", "Alergia"]
        self.hechos_actuales = {}

    def cargar_escenario(self, hechos):
        self.hechos_actuales = hechos

    def consultar_sintoma(self, sintoma):
        return self.hechos_actuales.get(sintoma, "No")

    def encadenamiento_hacia_atras(self, meta):
        print(f"  [Buscando evidencia para la meta: {meta}]")

        for regla in self.reglas:
            if regla["enfermedad"] == meta:
                print(f"    -> Evaluando {regla['nombre']}...")
                todas_condiciones_cumplidas = True

                for sintoma in regla["sintomas"]:
                    valor = self.consultar_sintoma(sintoma)
                    if valor == "Si":
                        print(f"       ✔ Síntoma '{sintoma}': Confirmado")
                    else:
                        print(f"       ✖ Síntoma '{sintoma}': Ausente (Fallo en la regla)")
                        todas_condiciones_cumplidas = False
                        break

                if todas_condiciones_cumplidas:
                    print(f"    ¡{regla['nombre']} se ha cumplido!")
                    return True

        return False

    def diagnosticar(self):
        print("-" * 50)
        for meta in self.metas:
            if self.encadenamiento_hacia_atras(meta):
                print("-" * 50)
                print(f" DIAGNÓSTICO FINAL: La enfermedad más probable es {meta} ")
                return meta

        print("-" * 50)
        print(" DIAGNÓSTICO FINAL: No se pudo determinar la enfermedad con los síntomas proporcionados.")
        return None


# ==========================================
# Ejecución de los Escenarios
# ==========================================
if __name__ == "__main__":
    sistema = MotorInferencia()

    # Escenario 1
    print("\n" + "=" * 50)
    print("EVALUANDO ESCENARIO 1: Posible gripa")
    escenario_1 = {
        "Fiebre": "Si",
        "Dolores_Cuerpo": "Si",
        "Tos_Seca": "Si",
        "Estornudos": "No",
        "Picazon_Ojos": "No"
    }
    sistema.cargar_escenario(escenario_1)
    sistema.diagnosticar()

    # Escenario 2
    print("\n" + "=" * 50)
    print("EVALUANDO ESCENARIO 2: Posible alergia")
    escenario_2 = {
        "Fiebre": "No",
        "Estornudos": "Si",
        "Picazon_Ojos": "Si",
        "Secrecion_Nasal_Transparente": "Si",
        "Dolores_Cuerpo": "No"
    }
    sistema.cargar_escenario(escenario_2)
    sistema.diagnosticar()

    # Escenario 3
    print("\n" + "=" * 50)
    print("EVALUANDO ESCENARIO 3: Posible resfriado")
    escenario_3 = {
        "Fiebre": "No",
        "Estornudos": "Si",
        "Secrecion_Nasal": "Si",
        "Garganta_Irritada": "Si",
        "Dolores_Cuerpo": "No",
        "Picazon_Ojos": "No"
    }
    sistema.cargar_escenario(escenario_3)
    sistema.diagnosticar()

    # Fiebre
    # Dolores de Cuerpo
    # Tos_Seca
    # Dolor_Cabeza_Fuerte
    # Fatiga_Extrema
    # Estornudos
    # Secrecion_Nasal
    # Garganta_Irritada
    # Congestion_Nasal
    # Dolor_Garganta_Leve
    # Picazon_Ojos
    # Secrecion_Nasal_Transparente
    # Expuesto_A_Alergeno
    # #