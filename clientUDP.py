import socket

def udp_client(server_ip="127.0.0.1", server_port=7):
    # Crea il socket UDP
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        while True:
            # Input da inviare
            message = input("Scrivi un messaggio (q per uscire): ")
            if message.lower() == "q":
                break

            # Invia al server
            client_socket.sendto(message.encode(), (server_ip, server_port))

            # Attende la risposta (max 1024 byte)
            data, addr = client_socket.recvfrom(1024)
            print(f"Risposta dal server {addr}: {data.decode()}")

    finally:
        client_socket.close()


if __name__ == "__main__":
    udp_client()
