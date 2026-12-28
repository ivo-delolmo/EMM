# =====================================================================
# parameter.py  -  ALLE Eingabewerte für Variante A und B an einer Stelle
# =====================================================================
# Beide Notebooks lesen diese Datei ein. So rechnen A und B garantiert mit
# denselben Werten, und der Vergleich ist fair.
#
# So füllt ihr die Datei aus:
#   1. Sucht nach "FEHLT" und ersetzt es durch euren Wert, z. B.
#          lifetime_heat_pump = 12
#      (12 ist hier nur ein Schreibbeispiel, kein Vorschlag!)
#   2. Dezimalzahlen mit PUNKT schreiben: 0.5, nicht 0,5
#   3. Wirkungsgrade als Anteil schreiben: 0.5, nicht 50
#   4. Quelle als Kommentar dahinter schreiben, das hilft beim Bericht
#   5. Speichern und im Notebook "Restart & Run All" klicken
#
# Einheiten überall: kW, kWh, €, kg CO2
# =====================================================================

FEHLT = None   # Markierung für "Wert fehlt noch" (nicht ändern)

# ---------------------------------------------------------------------
# 1) Werte, die schon in eurem Code standen
# ---------------------------------------------------------------------
residential_units = 100        # Wohneinheiten. Die Wärmedatei gilt für EIN Gebäude und wird damit multipliziert
                               # PRÜFEN: Passt die Zahl zum Stromlastgang (999 MWh/Jahr)?

p_nom_pv_max = 4000            # kW, eure 4 MW. Dient jetzt als OBERGRENZE für die PV-Größe
                               # PRÜFEN: Ist das so gemeint?

infeed_monetarisation = 0.078  # €/kWh Einspeisevergütung
                               # PRÜFEN: Im alten Code stand 0.000078 "€/MW". Gelesen als 7,8 ct/kWh

cop_heat_pump = 4              # kWh Wärme je kWh Strom (konstant)

lending_rate = 0.02            # Zinssatz, 2 %. PRÜFEN: stand bei euch schon als "prüfen"

# Hinweis: p_nom_heat_pump = 4 kW aus dem alten Code wird nicht mehr benutzt.
# PyPSA berechnet die Größe der Wärmepumpe jetzt selbst.

# ---------------------------------------------------------------------
# 2) FEHLENDE Werte für beide Varianten
# ---------------------------------------------------------------------
# --- Strom aus dem Netz: EINE der beiden Zeilen ausfüllen ---
strompreis_konstant = FEHLT    # €/kWh, ein fester Preis für das ganze Jahr
strompreis_datei    = "Großhandelspreise2025_Stunde.csv"    # oder Dateiname, z. B. "dyn_pricing.csv"
                               # Aufbau: Spalten "time,strompreis", 8760 Stunden, €/kWh, Dezimalpunkt

emissionsfaktor_netz = FEHLT   # kg CO2 je kWh Netzstrom (Strommix)

# --- Photovoltaik ---
capital_cost_pv = FEHLT        # € je kWp
lifetime_pv     = FEHLT        # Jahre

# --- Wärmepumpe ---
capital_cost_heat_pump = FEHLT # € je kW WÄRMEleistung (so steht es meist in der Literatur)
lifetime_heat_pump     = FEHLT # Jahre

# --- Heizstab (in Variante B gelten die Werte auch für den Heizstab am Basaltspeicher) ---
capital_cost_heat_register = FEHLT  # € je kW elektrisch
lifetime_heat_register     = FEHLT  # Jahre
eff_heat_register          = FEHLT  # Wirkungsgrad, Anteil 0 bis 1

# --- Warmwasserspeicher (Pufferspeicher) ---
capital_cost_service_water_storage = FEHLT  # € je kWh Speicherkapazität
lifetime_service_water_storage     = FEHLT  # Jahre
max_hours_service_water_storage    = FEHLT  # Stunden: so lange kann der volle Speicher mit voller Leistung entladen
eff_store_service_water_storage    = FEHLT  # Wirkungsgrad Beladen, Anteil 0 bis 1
eff_dispatch_service_water_storage = FEHLT  # Wirkungsgrad Entladen, Anteil 0 bis 1
standing_loss_service_water_storage = FEHLT # Wärmeverlust pro STUNDE, Anteil 0 bis 1

# ---------------------------------------------------------------------
# 3) FEHLENDE Werte nur für Variante B (Basaltspeicher)
# ---------------------------------------------------------------------
capital_cost_basalt_storage = FEHLT  # € je kWh Speicherkapazität (inkl. Wärmeübertrager zum Wärmenetz)
lifetime_basalt_storage     = FEHLT  # Jahre
max_hours_basalt_storage    = FEHLT  # Stunden: so lange kann der volle Speicher mit voller Leistung entladen
eff_store_basalt_storage    = FEHLT  # Wirkungsgrad Beladen, Anteil 0 bis 1
eff_dispatch_basalt_storage = FEHLT  # Wirkungsgrad Entladen, Anteil 0 bis 1
standing_loss_basalt_storage = FEHLT # Wärmeverlust pro STUNDE, Anteil 0 bis 1

# Mindestgröße des Basaltspeichers. 0 = PyPSA entscheidet frei (auch "gar nicht bauen").
# Eine Zahl > 0 erzwingt mindestens diese Größe, falls ihr einen festen Speicher untersuchen wollt.
min_kapazitaet_basalt_storage = 0    # kWh

# ---------------------------------------------------------------------
# 4) Optionale Daten: Das Modell läuft auch ohne sie
# ---------------------------------------------------------------------
warmwasser_datei = FEHLT       # z. B. "service_water_th_demand.csv", Bedarf des GANZEN Quartiers
                               # Aufbau: Spalten "time,thermal_load", 8760 Stunden, kW, Dezimalpunkt
                               # Ohne Datei fehlt das Warmwasser im Ergebnis!

cop_variabel = False           # True = COP stündlich aus der Außentemperatur berechnen
temperatur_datei = "carnot.csv"  # nur bei True nötig. Spalten "time,temperature", 8760 Stunden, °C, Zeit in UTC
guetegrad = FEHLT              # nur bei True nötig: Anteil des idealen Carnot-COP, den die Wärmepumpe erreicht
vorlauftemperatur = 55         # °C, euer Wert aus dem alten Code. Nur bei True benutzt


# =====================================================================
# Ab hier nichts ändern: automatische Prüfung der Eingaben
# =====================================================================
_NUR_B = [n for n in list(globals()) if n.endswith("_basalt_storage")]
_PFLICHT = {
    "emissionsfaktor_netz": "kg CO2/kWh",
    "capital_cost_pv": "€/kWp", "lifetime_pv": "Jahre",
    "capital_cost_heat_pump": "€/kW Wärme", "lifetime_heat_pump": "Jahre",
    "capital_cost_heat_register": "€/kW", "lifetime_heat_register": "Jahre", "eff_heat_register": "Anteil 0-1",
    "capital_cost_service_water_storage": "€/kWh", "lifetime_service_water_storage": "Jahre",
    "max_hours_service_water_storage": "Stunden", "eff_store_service_water_storage": "Anteil 0-1",
    "eff_dispatch_service_water_storage": "Anteil 0-1", "standing_loss_service_water_storage": "Anteil 0-1 pro Stunde",
    "capital_cost_basalt_storage": "€/kWh", "lifetime_basalt_storage": "Jahre",
    "max_hours_basalt_storage": "Stunden", "eff_store_basalt_storage": "Anteil 0-1",
    "eff_dispatch_basalt_storage": "Anteil 0-1", "standing_loss_basalt_storage": "Anteil 0-1 pro Stunde",
}


def _ist_zahl(wert):
    return isinstance(wert, (int, float)) and not isinstance(wert, bool)


def pruefe_parameter(variante):
    """Gibt eine Liste (Name, Einheit, Problem) aller fehlenden oder falschen Eingaben zurück."""
    werte = globals()
    probleme = []
    if strompreis_konstant is None and strompreis_datei is None:
        probleme.append(("strompreis_konstant ODER strompreis_datei", "€/kWh", "fehlt"))
    if strompreis_konstant is not None and strompreis_datei is not None:
        probleme.append(("strompreis_konstant / strompreis_datei", "€/kWh", "nur eine der beiden Zeilen ausfüllen"))

    pruefliste = {n: e for n, e in _PFLICHT.items() if variante == "B" or n not in _NUR_B}
    pruefliste |= {"residential_units": "Anzahl", "p_nom_pv_max": "kW", "infeed_monetarisation": "€/kWh",
                   "cop_heat_pump": "kWh/kWh", "lending_rate": "Anteil 0-1"}
    if strompreis_konstant is not None:
        pruefliste["strompreis_konstant"] = "€/kWh"
    if variante == "B":
        pruefliste["min_kapazitaet_basalt_storage"] = "kWh"
    if cop_variabel:
        pruefliste["guetegrad"] = "Anteil 0-1"

    for name, einheit in pruefliste.items():
        wert = werte[name]
        if wert is None:
            probleme.append((name, einheit, "fehlt"))
        elif not _ist_zahl(wert):
            probleme.append((name, einheit, "keine Zahl (Dezimalpunkt statt Komma benutzen)"))
        elif "Anteil" in einheit and not 0 <= wert <= 1:
            probleme.append((name, einheit, "muss zwischen 0 und 1 liegen"))
        elif wert <= 0 and (name.startswith(("lifetime", "max_hours", "eff_", "cop_")) or name in ("guetegrad", "lending_rate")):
            probleme.append((name, einheit, "muss größer als 0 sein"))
    return probleme


def alle_parameter():
    """Alle Eingabewerte als Wörterbuch. Der Vergleich prüft damit, ob A und B dieselben Werte hatten."""
    return {n: w for n, w in globals().items()
            if not n.startswith("_") and n != "FEHLT" and (w is None or isinstance(w, (int, float, str)))}
