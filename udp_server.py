import socket
import os
from faker import Faker

fake = Faker()

server_address = "/tmp/udp_socket_file"

# 既にソケットファイルがあれば削除
try:
    os.unlink(server_address)
except FileNotFoundError:
    pass

sock = socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM)
sock.bind(server_address)

print("UDP server started on", server_address)

while True:
    print("waiting to receive message")
    data, address = sock.recvfrom(4096)

    print(f"received {data} from {address}")

    # faker で偽メッセージ生成
    response = fake.sentence()

    sock.sendto(response.encode(), address)
    print(f"sent fake response: {response}")
