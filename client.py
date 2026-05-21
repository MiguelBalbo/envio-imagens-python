import socket
import os

def enviar_arquivo():

    # 1. Solicita o ip e porta do server
    host = input("Digite o ip do servidor aqui: ")

    while True:
        porta = input("Digite a porta do servidor aqui: ")

        try:
            porta = int(porta)
            break
        except ValueError:
            print("Erro: Digite a porta certa, coleguinha.")


    # 2. Solicita o caminho do arquivo até que seja válido
    while True:
        caminho_arquivo = input("Digite o caminho completo do arquivo: ").strip()
        
        # Específico para o macOS: 
        # Aparentemente, ao arrastar arquivos pro terminal, ele adiciona aspas e barras de escape (sem você ver).
        # (Infelizmente não tem como colocar linux nos macs novos :< )
        caminho_arquivo = caminho_arquivo.strip("'").strip('"').replace("\\ ", " ")

        if os.path.exists(caminho_arquivo) and os.path.isfile(caminho_arquivo):
            break
        else:
            print("Erro: O arquivo não foi encontrado, coleguinha.")


    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            print(f"[*] Conectando a {host}:{porta}...")
            s.connect((host, porta))

            # 3. Envia extensão do arquivo
            # Aparentemente, é colocado um preenchimento com \x00, para o servidor conseguir ler e identificar aonde termina a extensão. Aqui eu coloco um limite de 255, porque o limite de uma extensão é 255 bytes (incluindo o ponto) no EXT4.
            _, extensao = os.path.splitext(caminho_arquivo)
            extensao_bytes = extensao.encode('utf-8')
            s.sendall(extensao_bytes.ljust(255, b'\x00'))

            # 4. Envia o conteúdo do arquivo em blocos (chunks)
            print(f"[*] Enviando {os.path.basename(caminho_arquivo)}...")
            with open(caminho_arquivo, "rb") as f:
                while (bloco := f.read(4096)):
                    s.sendall(bloco)
            
            print("[+] Envio concluído!")

    except Exception as e:
        print(f"[-] Ocorreu um erro: {e}")

if __name__ == "__main__":
    try:
        enviar_arquivo()
    except KeyboardInterrupt:
            print("\n[!] Até logo!")