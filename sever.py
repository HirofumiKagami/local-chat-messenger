import socket
import os

# UNIXドメインソケット（ストリーム）
sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)

server_address = '/tmp/socket_file'

# すでに存在していたら削除
try:
    os.unlink(server_address)
except FileNotFoundError:
    pass

print(f'starting up on {server_address}')

# アドレスにバインド
sock.bind(server_address)

# 接続待ち
sock.listen(1)

while True:
    print('waiting for a connection')
    connection, client_address = sock.accept()
    try:
        print('connection established')

        while True:
            data = connection.recv(16)
            if data:
                data_str = data.decode('utf-8')
                print('received:', data_str)

                response = 'Processing ' + data_str
                connection.sendall(response.encode())
            else:
                print('no more data')
                break
    finally:
        print('closing connection')
        connection.close()
