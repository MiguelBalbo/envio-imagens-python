import socket
import threading
import os
import sys
import traceback
import hashlib

def tratar_cliente(client_socket, address):
    print(f"[*] Conexão estabelecida com {address}")
    try:
        # Define o caminho da pasta Pictures do usuário atual
        save_dir = os.path.expanduser("~/Pictures")
        os.makedirs(save_dir, exist_ok=True)

        #inicializa o sha256
        sha256 = hashlib.sha256()

        #cria arquivo temporário (com ponto na frente pra ficar oculto)
        temp_filepath = os.path.join(save_dir, f".temp.bin")
        print(f"[*] Recebendo Arquivo...")

        # Abre o arquivo em modo de escrita binária ("wb")
        with open(temp_filepath, "wb") as f:
            while True:
                data = client_socket.recv(4096)
                if not data:
                    break
                f.write(data)
                sha256.update(data)
        
        filepath = os.path.join(save_dir, f"{sha256.hexdigest()}.png")

        os.rename(temp_filepath, filepath)
        print(f"[+] Arquivo salvo com sucesso em {filepath}")
    except Exception:
        traceback.print_exc()
    finally:
        client_socket.close()

if __name__ == "__main__":
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        # easter egg - porta é o número da fatec
        s.bind(("0.0.0.0", 2983))
        s.listen(1)
        print("[*] Servidor aguardando conexões na porta 2983...")
        while True:
            try:
                (client, address) = s.accept()
                threading.Thread(target=tratar_cliente, args=(client, address)).start()
            except KeyboardInterrupt:
                print("\n[!] Encerrando servidor.")
                sys.exit(0)
            except Exception:
                traceback.print_exc()