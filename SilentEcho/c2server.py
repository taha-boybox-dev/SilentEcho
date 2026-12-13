import socket
import threading
import time, psutil

uptime = time.time() - psutil.boot_time()
HOST = '0.0.0.0'
PORT = 8080


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)   # (۱)
    server.bind((HOST, PORT))
    server.listen(5)
    print(f'[*]Listening on {HOST}:{PORT}')
    while True:
        client, address = server.accept()
        print(f'[*]Connected by {address[0]}:{address[1]}')
        client_handler = threading.Thread(target=handler_client, args=(client, address))
        client_handler.start()


def handler_client(client_socket, address):
    with client_socket as sock:                                    # (۲)
        while True:
            resp = sock.recv(100000)
            if not resp:                                           # (۳)
                return
            raw_resp = resp.decode('utf-8', errors='replace')
            print(f'[*]Received {raw_resp!r} from {address}')      # (۴)

            parts = raw_resp.split(None, 1)                        # (۵)
            if not parts:
                return
            first = parts[0]
            second = parts[1].strip() if len(parts) > 1 else ''

            if first == '/get_task':
                with open('command.txt', 'a+') as f:
                    f.seek(0)                                      # (۶)
                    res = f.read()
                sock.sendall(res.encode('utf-8'))
            elif first == '/send_result':
                line = f"{time.strftime(f'{address[0]}_%Y-%m-%d-%H:%M:%S')} "    # (۷)
                with open(f'result/{line}.txt', 'a', encoding='utf-8') as f:
                    f.write(second + '\n')                         # (۸)

if __name__ == '__main__':
    main()