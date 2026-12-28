import socket

ip = "10.0.2.4"   # IP actual de srv-ubuntu: compruébala con ip a
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(2)
s.connect((ip, 22))
banner = s.recv(1024)
s.close()
print(banner.decode().strip())
