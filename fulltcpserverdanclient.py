import socket
import threading
import time

def run_server():
    HOST = '127.0.0.1'
    PORT = 65437

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"[SERVER] Listening on {HOST}:{PORT} ... ")

        conn, addr = s.accept()
        with conn:
            print(f"[SERVER] Connected by {addr}")
            
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                pesan = data.decode()
                print(f"[SERVER] Diterima: {pesan}")
                if pesan.lower() == "exit":
                    print("[SERVER] Client keluar.")
                    break
                
                conn.sendall(b"Pesan diterima dari server!")


def run_client():
    HOST = '127.0.0.1'
    PORT = 65437

    time.sleep(1)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        while True:
            pesan = input("Ketik pesan (ketik 'exit' untuk keluar): ")
            if pesan.lower() == "exit":
                print("[CLIENT] Keluar dari program.")
                s.sendall(pesan.encode())
                break
            s.sendall(pesan.encode())
            data = s.recv(1024)
            
            print(f"[CLIENT] Diterima: {data.decode()}")


if __name__ == "__main__":
    t1 = threading.Thread(target=run_server)
    t2 = threading.Thread(target=run_client)
    t1.start()
    t2.start()
    t1.join()
    t2.join()