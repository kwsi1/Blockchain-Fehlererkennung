
import hashlib
from decimal import Decimal, InvalidOperation


# ==========================================
# 1. HASHFUNKTION
# ==========================================

def berechne_hash(daten):
    return hashlib.sha256(
        daten.encode("utf-8")
    ).hexdigest()


# ==========================================
# 2. BETRAG EINGEBEN
# ==========================================

def betrag_eingeben(frage):
    while True:
        try:
            eingabe = input(frage).replace(",", ".")
            betrag = Decimal(eingabe)

            if not betrag.is_finite() or betrag < 0:
                print("Bitte einen gültigen Betrag eingeben.")
                continue

            return f"{betrag:.2f}"

        except InvalidOperation:
            print("Ungültige Eingabe! Bitte eine Zahl eingeben.")


# ==========================================
# 3. BLOCK ERSTELLEN
# ==========================================

def erstelle_block(nummer, daten, vorheriger_hash):

    eigener_hash = berechne_hash(
        daten + vorheriger_hash
    )

    return {
        "nummer": nummer,
        "daten": daten,
        "vorheriger_hash": vorheriger_hash,
        "hash": eigener_hash
    }


# ==========================================
# 4. HASHWERTE ANZEIGEN
# ==========================================

def blockchain_anzeigen(blockchain):

    print("\n======================================")
    print("       DEINE BLOCKCHAIN")
    print("======================================")

    for block in blockchain:

        print(f"\nBLOCK {block['nummer']}")
        print("--------------------------------------")

        print("Transaktion:", block["daten"])

        print("\nVorheriger Hash:")
        print(block["vorheriger_hash"])

        print("\nEigener Hash:")
        print(block["hash"])


# ==========================================
# 5. BLOCKCHAIN ÜBERPRÜFEN
# ==========================================

def blockchain_pruefen(blockchain):

    print("\n======================================")
    print("       BLOCKCHAIN-PRÜFUNG")
    print("======================================")

    alles_gueltig = True
    vorheriger_hash = "0" * 64

    for block in blockchain:

        nummer = block["nummer"]

        # Vorherigen Hash überprüfen
        if block["vorheriger_hash"] != vorheriger_hash:

            print(f"\nBLOCK {nummer}: UNGÜLTIG")
            print("Vorheriger Hash stimmt nicht überein!")

            alles_gueltig = False

        # Eigenen Hash neu berechnen
        neuer_hash = berechne_hash(
            block["daten"] + block["vorheriger_hash"]
        )

        if neuer_hash != block["hash"]:

            print(f"\nBLOCK {nummer}: UNGÜLTIG")
            print("Daten oder Hash wurden verändert!")

            alles_gueltig = False

        elif block["vorheriger_hash"] == vorheriger_hash:

            print(f"\nBLOCK {nummer}: GÜLTIG")

        # Berechneten Hash für Folgeblock verwenden
        vorheriger_hash = neuer_hash

    print("\n======================================")

    if alles_gueltig:
        print("ERGEBNIS: BLOCKCHAIN IST GÜLTIG!")
    else:
        print("ERGEBNIS: MANIPULATION ERKANNT!")
        print("BLOCKCHAIN IST NICHT MEHR GÜLTIG.")

    return alles_gueltig


# ==========================================
# 6. MANIPULATION
# ==========================================

def block_manipulieren(blockchain):

    print("\n======================================")
    print("       MANIPULATIONSEXPERIMENT")
    print("======================================")

    nummer = input(
        "\nWelchen Block möchtest du verändern (1-3)? "
    )

    if nummer not in ["1", "2", "3"]:
        print("Ungültige Blocknummer!")
        return

    index = int(nummer) - 1
    block = blockchain[index]

    print("\nBisherige Transaktion:")
    print(block["daten"])

    # Ursprüngliche Werte speichern
    alter_hash = block["hash"]
    alter_verweis = block["vorheriger_hash"]

    neuer_betrag = betrag_eingeben(
        "\nWelchen neuen Betrag möchtest du einsetzen? "
    )

    # Transaktionsdaten verändern
    empfaenger = [
        "Ben",
        "Chris",
        "Dana"
    ]

    sender = [
        "Anna",
        "Ben",
        "Chris"
    ]

    block["daten"] = (
        f"{sender[index]} zahlt "
        f"{empfaenger[index]} {neuer_betrag} Euro"
    )

    # Neuen Hash berechnen, aber nicht speichern!
    neuer_hash = berechne_hash(
        block["daten"] + block["vorheriger_hash"]
    )

    # --------------------------------------
    # VERGLEICH DER HASHWERTE
    # --------------------------------------

    print("\n======================================")
    print("       HASHWERT-VERGLEICH")
    print("======================================")

    print("\nVeränderter Block:", nummer)

    print("\nALTER HASHWERT:")
    print(alter_hash)

    print("\nNEU BERECHNETER HASHWERT:")
    print(neuer_hash)

    if alter_hash != neuer_hash:
        print("\nERGEBNIS: HASHWERTE SIND UNTERSCHIEDLICH!")
    else:
        print("\nERGEBNIS: HASHWERTE SIND IDENTISCH!")

    # --------------------------------------
    # VORHERIGEN BLOCK ANZEIGEN
    # --------------------------------------

    if index > 0:

        print("\n======================================")
        print("       VORHERIGER BLOCK")
        print("======================================")

        vorheriger_block = blockchain[index - 1]

        print("Block:", vorheriger_block["nummer"])
        print("Hashwert:")
        print(vorheriger_block["hash"])

    else:
        print("\nBlock 1 ist der Startblock.")

    # --------------------------------------
    # NACHFOLGENDEN BLOCK ANZEIGEN
    # --------------------------------------

    if index < len(blockchain) - 1:

        print("\n======================================")
        print("       NACHFOLGENDER BLOCK")
        print("======================================")

        naechster_block = blockchain[index + 1]

        print("Block:", naechster_block["nummer"])

        print("\nGespeicherter vorheriger Hash:")
        print(naechster_block["vorheriger_hash"])

        print("\nEigener Hash des Folgeblocks:")
        print(naechster_block["hash"])

        print("\nStimmt der Verweis mit dem neuen Hash überein?")

        if naechster_block["vorheriger_hash"] == neuer_hash:
            print("JA")
        else:
            print("NEIN! HASH-VERKETTUNG UNGÜLTIG!")

    else:
        print("\nEs gibt keinen nachfolgenden Block.")

    # --------------------------------------
    # GESAMTE BLOCKCHAIN PRÜFEN
    # --------------------------------------

    blockchain_pruefen(blockchain)


# ==========================================
# 7. HAUPTPROGRAMM
# ==========================================

print("======================================")
print("       BLOCKCHAIN-EXPERIMENT")
print("======================================")

print("\nLege deine eigenen Transaktionsbeträge fest!")

betrag1 = betrag_eingeben(
    "Anna zahlt Ben wie viel Euro? "
)

betrag2 = betrag_eingeben(
    "Ben zahlt Chris wie viel Euro? "
)

betrag3 = betrag_eingeben(
    "Chris zahlt Dana wie viel Euro? "
)


# Startwert
start_hash = "0" * 64


# Drei Blöcke erstellen
block1 = erstelle_block(
    1,
    f"Anna zahlt Ben {betrag1} Euro",
    start_hash
)

block2 = erstelle_block(
    2,
    f"Ben zahlt Chris {betrag2} Euro",
    block1["hash"]
)

block3 = erstelle_block(
    3,
    f"Chris zahlt Dana {betrag3} Euro",
    block2["hash"]
)


blockchain = [block1, block2, block3]


# Hashwerte aller Blöcke anzeigen
blockchain_anzeigen(blockchain)


# Ursprüngliche Blockchain überprüfen
print("\nURSPRÜNGLICHE KONTROLLE:")
blockchain_pruefen(blockchain)


# Manipulation durchführen
block_manipulieren(blockchain)
