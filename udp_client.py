import socket
import os

server_address = "/tmp/udp_socket_file"
client_address = "/tmp/udp_client_socket"

try:
    os.unlink(client_address)
except FileNotFoundError:
    pass

sock = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM)
sock.bind(client_address)

try:
    message = input("Enter message to send: ")
    print("sending:", message)

    sock.sendto(message.encode(), server_address)

    print("waiting for response")
    data, _ = sock.recvfrom(4096)
    print("server response:", data.decode())

finally:
    print("closing socket")
    sock.close()
