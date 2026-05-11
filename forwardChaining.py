class SistemaExpertoComida:
    def __init__(self, hambre, dinero, minutos_cocinar, ganas_cocinar):
        self.estado = {
            "hambre": hambre,
            "dinero": dinero,
            "minutos_cocinar": minutos_cocinar,
            "ganas_cocinar": ganas_cocinar,
            "hechos_deducidos": set()  # Aquí guardamos las deducciones
        }

        # Cargamos las reglas al instanciar la clase
        self.reglas = self._definir_reglas()

    # --- MÉTODOS DE CONDICIÓN ---

    def _cond_alcanza_pizza(self):
        return self.estado["dinero"] >= 99

    def _cond_presupuesto_bajo(self):
        return self.estado["dinero"] < 99

    def _cond_dispuesto_cocinar(self):
        return self.estado["ganas_cocinar"] == "Muchas" and self.estado["minutos_cocinar"] >= 45

    def _cond_requiere_comida_pesada(self):
        return self.estado["hambre"] == "Alto"

    def _cond_necesita_alta_proteina(self):
        return "requiere_comida_pesada" in self.estado["hechos_deducidos"]

    def _cond_sug_pollo(self):
        hechos = self.estado["hechos_deducidos"]
        return "necesita_alta_proteina" in hechos and "dispuesto_a_cocinar_complejo" in hechos

    def _cond_sug_tacos(self):
        hechos = self.estado["hechos_deducidos"]
        return "necesita_alta_proteina" in hechos and "dispuesto_a_cocinar_complejo" not in hechos and "alcanza_pizza" in hechos

    def _cond_sug_little_caesars(self):
        hechos = self.estado["hechos_deducidos"]
        return self.estado["hambre"] == "Medio" and "alcanza_pizza" in hechos and self.estado[
            "ganas_cocinar"] == "Pocas"

    def _cond_sug_hacer_pizza(self):
        hechos = self.estado["hechos_deducidos"]
        return self.estado["hambre"] == "Medio" and "alcanza_pizza" in hechos and self.estado[
            "ganas_cocinar"] == "Muchas"

    def _cond_sug_sandwich(self):
        hechos = self.estado["hechos_deducidos"]
        return self.estado["hambre"] == "Medio" and "presupuesto_bajo" in hechos and self.estado[
            "ganas_cocinar"] == "Pocas"

    def _cond_sug_esperar(self):
        return self.estado["hambre"] == "Bajo"

    # --- DEFINICIÓN DE REGLAS ---
    def _definir_reglas(self):
        return [
            {"id": "R1", "condicion": self._cond_alcanza_pizza, "consecuente": "alcanza_pizza"},
            {"id": "R2", "condicion": self._cond_presupuesto_bajo, "consecuente": "presupuesto_bajo"},
            {"id": "R3", "condicion": self._cond_dispuesto_cocinar, "consecuente": "dispuesto_a_cocinar_complejo"},
            {"id": "R4", "condicion": self._cond_requiere_comida_pesada, "consecuente": "requiere_comida_pesada"},
            {"id": "R5", "condicion": self._cond_necesita_alta_proteina, "consecuente": "necesita_alta_proteina"},
            {"id": "R6", "condicion": self._cond_sug_pollo,
             "consecuente": "SUGERENCIA: Hacer unas pechugas de pollo con arroz y verduras"},
            {"id": "R7", "condicion": self._cond_sug_tacos,
             "consecuente": "SUGERENCIA: Pedir unos buenos tacos de asada o un sushi"},
            {"id": "R8", "condicion": self._cond_sug_little_caesars,
             "consecuente": "SUGERENCIA: Comprar Hot and Ready de Little Caesars (come 4, guarda 4)"},
            {"id": "R9", "condicion": self._cond_sug_hacer_pizza,
             "consecuente": "SUGERENCIA: Podrías comprar los ingredientes para hacer una Pizza"},
            {"id": "R10", "condicion": self._cond_sug_sandwich,
             "consecuente": "SUGERENCIA: Hacer un sandwich y calentarlo en el microondas"},
            {"id": "R11", "condicion": self._cond_sug_esperar, "consecuente": "SUGERENCIA: Espera a tener más hambre"}
        ]

    # --- MOTOR DE INFERENCIA ---
    def procesar(self):
        nuevos_hechos = True
        iteracion = 1

        while nuevos_hechos:
            nuevos_hechos = False
            print(f"\n--- Iteración {iteracion} ---")

            for regla in self.reglas:
                se_cumple = regla["condicion"]()
                consecuente = regla["consecuente"]

                if se_cumple and consecuente not in self.estado["hechos_deducidos"]:
                    self.estado["hechos_deducidos"].add(consecuente)
                    print(f"Regla {regla['id']} disparada. Nuevo hecho: {consecuente}")
                    nuevos_hechos = True

            iteracion += 1

    def mostrar_resultados(self):
        print("\n=== CONCLUSIONES FINALES ===")
        for hecho in self.estado["hechos_deducidos"]:
            if hecho.startswith("SUGERENCIA"):
                print(f"-> {hecho}")


# ==========================================
# EJECUCIÓN DEL PROGRAMA
# ==========================================

mi_sistema = SistemaExpertoComida(
    hambre="Bajo", #Bajo / Medio / Alto
    dinero=150,
    minutos_cocinar=50,
    ganas_cocinar="Muchas" # Pocas / Muchas
)

# Arrancamos el Forward Chaining
mi_sistema.procesar()

# Imprimimos la comida sugerida
mi_sistema.mostrar_resultados()