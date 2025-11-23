import requests
import time
import random
import threading
from datetime import datetime

# On scanne large, mais on ne garde QUE les Crosty Poulet
IDS = list(range(31000, 33000))  # toute la zone connue + future

print(" CROSTY POULET HUNTER ÉTERNEL ACTIVÉ ")
print("Seul le roi des gains sortira. Le reste crève.\n")

def crosty_hunter(id):
    while True:
        try:
            url = f"https://review.synthetiz.fr/claim-gift.php?id={id}"
            headers = {
                "User-Agent": random.choice([
                    "Mozilla/5.0 (iPhone; CPU iPhone OS 18_9 like Mac OS X)",
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                    "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36"
                ])
            }
            r = requests.get(url, headers=headers, timeout=10)
            text = r.text.lower()
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # Doit être Cheese Nan
            if "le cheese nan" not in text and "cheese nan" not in text:
                time.sleep(12)
                continue

            # Doit être ACTIF (pas déjà réclamé, pas expiré)
            if any(x in text for x in ["déjà réclamé", "expiré", "invalid", "aucun gain", "already"]):
                time.sleep(12)
                continue

            # CROSTY POULET ONLY – on ignore dessert, burger, canette, tout
            if "crosty" in text or "cro sty" in text or "poulet" in text and "crosty" in text:
                print(f"\n CROSTY POULET ACTIF – LE ROI EST LÀ ")
                print(f" ID → {id}")
                print(f" Lien → {url}")
                print(f" Heure → {now}\n")
                print("="*60)
            # Si c'est pas Crosty → on ferme sa gueule
            else:
                pass  # silence total

            time.sleep(12)  # ultra gentil avec le serveur

        except:
            time.sleep(12)

# 12 threads max → rapide mais pas DoS (Render accepte tranquille)
for id in IDS[::40]:  # on prend 1 ID sur 40 pour couvrir large sans tout saturer
    if len([t for t in threading.enumerate() if t.name != "MainThread"]) < 12:
        threading.Thread(target=crosty_hunter, args=(id,), daemon=True).start()
        time.sleep(1)

print(" 12 CHASSEURS DE CROSTY POULET LANCÉS SUR RENDER ")
print("Seul le Graal sortira. Jamais de spam. Jamais de déchet.\n")
while True:
    time.sleep(3600)  # garde le worker vivant
