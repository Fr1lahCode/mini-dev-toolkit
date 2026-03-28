import socket

def check_port(host: str, port: int) -> bool:
    """
    Check if a TCP port is open on a given host.
    Returns True if open, False otherwise.
    """
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    result = sock.connect_ex((host, port))
    sock.close()

    return result == 0