import subprocess
import json
import math

# Definição de Cores ANSI
RESET = "\033[0m"
VERDE = "\033[1;32m"
AMARELO = "\033[1;33m"
VERMELHO = "\033[1;31m"
AZUL = "\033[1;34m"
NEGRITO = "\033[1m"

def calcular_distancia(rssi, freq_mhz):
    # Estimativa simples de distância em metros
    # FSPL (Free Space Path Loss) modificado
    exp = (27.55 - (20 * math.log10(freq_mhz)) + abs(rssi)) / 20.0
    return round(pow(10, exp), 2)

def get_status_sinal(rssi):
    if rssi >= -50:
        return f"{VERDE}Excelente{RESET}"
    elif -70 <= rssi < -50:
        return f"{AMARELO}Médio/Bom{RESET}"
    else:
        return f"{VERMELHO}Ruim{RESET}"

def escaneia_redes():
    print(f"{AZUL}== Scan de Redes Ativo =={RESET}\n")
    
    try:
        resultado = subprocess.check_output(["termux-wifi-scaninfo"])
        redes = json.loads(resultado)

        if not redes:
            print("Nenhuma rede encontrada. Verifique o GPS.")
            return

        print(f"{NEGRITO}{'SSID':<20} | {'Sinal':<15} | {'Status':<15} | {'Dist. Est.'}{RESET}")
        print("-" * 65)

        for rede in redes:
            ssid = rede.get('ssid', 'Oculta')[:20] # Limita tamanho do nome
            rssi = rede.get('rssi', 0)
            freq = rede.get('frequency', 2400)
            
            status = get_status_sinal(rssi)
            distancia = calcular_distancia(rssi, freq)
            
            print(f"{ssid:<20} | {rssi:>4} dBm    | {status:<24} | ~{distancia}m")

    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    escaneia_redes()