import socket
import threading
import sys

BROADCAST_IP = '255.255.255.255'

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 5005

def receive_messages(sock):
    """Funcție care rulează în fundal pentru a primi mesaje."""
    while True:
        try:
            data, addr = sock.recvfrom(1024)
            message = data.decode('utf-8')

            print(f"\n[Primit de la {addr[0]}:{addr[1]}] -> {message}")
            print("Tu: ", end="", flush=True)
        except Exception as e:
            print(f"\nEroare la primire: {e}")
            break

def start_chat():

    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
 
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        sock.bind(('', PORT))
        
    except socket.error as e:
        print(f"Eroare la crearea socket-ului: {e}")
        sys.exit()

    print(f"--- Chat UDP activ pe PORTUL: {PORT} ---")
    print("COMENZI:")
    print("1. Pentru GENERAL: Scrie mesajul pur și simplu")
    print("2. Pentru PRIVAT:  Scrie @IP PORT mesaj (ex: @127.0.0.1 5006 Salut)")
    print("---------------------------------------------------------")

    # Pornim thread-ul de primire
    threading.Thread(target=receive_messages, args=(sock,), daemon=True).start()

    while True:
        try:
            msg = input("Tu: ")
            
            if msg.startswith("@"):

                parts = msg.split(" ", 2)
                if len(parts) < 3:
                    print("Format incorect! Folosește: @IP PORT mesaj")
                    continue
                    
                target_ip = parts[0][1:] 
                target_port = int(parts[1])
                content = parts[2]
                
                sock.sendto(f"(Privat) {content}".encode('utf-8'), (target_ip, target_port))
            else:

                sock.sendto(f"(General) {msg}".encode('utf-8'), (BROADCAST_IP, 5005))
                sock.sendto(f"(General) {msg}".encode('utf-8'), (BROADCAST_IP, 5006))
                
        except Exception as e:
            print(f"Eroare la trimitere: {e}")

if __name__ == "__main__":
    start_chat()