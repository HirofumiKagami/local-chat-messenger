import socket
import sys

sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)

server_address = '/tmp/socket_file'
print(f'connecting to {server_address}')

try:
    sock.connect(server_address)
except socket.error as err:
    print(err)
    sys.exit(1)

try:
    message = b'Hello from client'
    print('sending:', message)
    sock.sendall(message)

    data = sock.recv(32)
    print('received:', data.decode())
finally:
    print('closing socket')
    sock.close()

