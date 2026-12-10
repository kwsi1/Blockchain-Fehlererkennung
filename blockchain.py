
import hashlib

# SHA-256 Hash berechnen
def berechne_hash(daten):
    return hashlib.sha256(
        daten.encode("utf-8")
    ).hexdigest()


# Betrag vom Nutzer einlesen
def betrag_eingeben(frage):
    while True:
        eingabe = input(frage).replace(",", ".")
        try:
            betrag = float(eingabe)
            if betrag < 0:
                print("Bitte einen positiven Betrag eingeben.")
                continue
            return f"{betrag:.2f}"
        except ValueError:
            print("Ungültige Eingabe! Bitte eine Zahl eingeben.")


# Block erstellen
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


# Blockchain überprüfen
def blockchain_pruefen(blockchain):
    print("\n========== BLOCKCHAIN-PRÜFUNG ==========")

    vorheriger_hash = "0" * 64
    alles_gueltig = True

    for block in blockchain:

        # Vorherigen Hash kontrollieren
        if block["vorheriger_hash"] != vorheriger_hash:
            print(f"BLOCK {block['nummer']}: UNGÜLTIG")
            print("Fehler: Vorheriger Hash stimmt nicht!")
            alles_gueltig = False

        # Eigenen Hash kontrollieren
        neuer_hash = berechne_hash(
            block["daten"] + block["vorheriger_hash"]
        )

        if neuer_hash != block["hash"]:
            print(f"BLOCK {block['nummer']}: UNGÜLTIG")
            print("Fehler: Daten wurden verändert!")
            alles_gueltig = False
        elif block["vorheriger_hash"] == vorheriger_hash:
            print(f"BLOCK {block['nummer']}: GÜLTIG")

        # Berechneten Hash als Grundlage für
        # den nächsten Block verwenden
        vorheriger_hash = neuer_hash

    print("\n========================================")

    if alles_gueltig:
        print("ERGEBNIS: BLOCKCHAIN IST GÜLTIG!")
    else:
        print("ERGEBNIS: MANIPULATION ERKANNT!")
        print("Die Blockchain ist NICHT mehr gültig.")

    return alles_gueltig


# ==========================================
# HAUPTPROGRAMM
# ==========================================

print("====================================")
print("       BLOCKCHAIN-EXPERIMENT")
print("====================================")

print("\nLege selbst die Transaktionsbeträge fest!")

betrag1 = betrag_eingeben(
    "Anna zahlt Ben wie viel Euro? "
)

betrag2 = betrag_eingeben(
    "Ben zahlt Chris wie viel Euro? "
)

betrag3 = betrag_eingeben(
    "Chris zahlt Dana wie viel Euro? "
)


# Drei Blöcke erstellen
start_hash = "0" * 64

block1 = erstelle_block(
    1, f"Anna zahlt Ben {betrag1} Euro", start_hash
)

block2 = erstelle_block(
    2, f"Ben zahlt Chris {betrag2} Euro", block1["hash"]
)

block3 = erstelle_block(
    3, f"Chris zahlt Dana {betrag3} Euro", block2["hash"]
)

blockchain = [block1, block2, block3]


# Blockchain anzeigen
print("\n========== DEINE BLOCKCHAIN ==========")

for block in blockchain:
    print(f"\nBlock {block['nummer']}")
    print("Daten:", block["daten"])
    print("Hash:", block["hash"][:20] + "...")
    
# Erste Überprüfung
print("\nErste Überprüfung:")
blockchain_pruefen(blockchain)


# ==========================================
# MANIPULATIONSEXPERIMENT
# ==========================================

print("\n========== MANIPULATIONSTEST ==========")

print("Du kannst jetzt einen Block verändern.")

nummer = input(
    "Welchen Block möchtest du verändern (1-3)? "
)

if nummer in ["1", "2", "3"]:

    block = blockchain[int(nummer) - 1]

    print("\nBisherige Transaktion:")
    print(block["daten"])

    neuer_betrag = betrag_eingeben(
        "Welchen neuen Betrag möchtest du einsetzen? "
    )

    # Nur die Daten verändern!
    # Der gespeicherte Hash bleibt unverändert.
    if block["nummer"] == 1:
        block["daten"] = (
            f"Anna zahlt Ben {neuer_betrag} Euro"
        )
    elif block["nummer"] == 2:
        block["daten"] = (
            f"Ben zahlt Chris {neuer_betrag} Euro"
        )
    else:
        block["daten"] = (
            f"Chris zahlt Dana {neuer_betrag} Euro"
        )

    print("\nTransaktion wurde geändert!")

    # Erneute Überprüfung
    blockchain_pruefen(blockchain)

else:
    print("Ungültige Blocknummer!")
