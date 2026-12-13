import base64
import socket
import threading
import time, psutil

uptime = time.time() - psutil.boot_time()
HOST = '0.0.0.0'
PORT = 8080


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)
    print(f'[*]Listening on {HOST}:{PORT}')
    while True:
        client, address = server.accept()
        print(f'[*]Connected by {address[0]}:{address[1]}')
        client_handler = threading.Thread(target=handler_client, args=(client, address))
        client_handler.start()


def handler_client(client_socket, address):
    with client_socket as sock:
        while True:
            resp = sock.recv(100000)
            if not resp:
                return
            raw_resp = resp.decode('utf-8', errors='replace')
            print(f'[*]Received {raw_resp!r} from {address}')

            parts = raw_resp.split(None, 1)
            if not parts:
                return
            first = parts[0]
            second = parts[1].strip() if len(parts) > 1 else ''

            if first == 'L2dldF90YXNr':
                print("i send commands")
                with open('../command.txt', 'a+') as f:
                    f.seek(0)
                    res = f.read()
                    res=base64.b64encode(res.encode()).decode()
                sock.sendall(res)
            elif first == 'L3NlbmRfcmVzdWx0':
                line = f"{time.strftime(f'{address[0]}_%Y-%m-%d-%H:%M:%S')} "
                second = base64.b64decode(second)

                with open(f'result/{line}.txt', 'a', encoding='utf-8') as f:
                    f.write( second.decode() + '\n')

if __name__ == '__main__':
    main()