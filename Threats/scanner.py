import socket

class PortScanner:
    def __init__(self, target, port_range):
        self.target     : str   = target
        self.port_range : tuple = port_range
        self.open_ports : list  = [] 

        for port in range(port_range[0], port_range[1] + 1):
            self.scan_port(port)

    def scan_port(self, port):
        ipv4_socket     = socket.socket(socket.AF_INET,
                                    socket.SOCK_STREAM)
        ipv4_socket.settimeout(0.5)
        
        connection      = ipv4_socket.connect_ex((self.target,
                                                  port))
          
            
        if connection == 0:
            print(f"Port {port} is Open")
            self.open_ports.append(port)
            ipv4_socket.close()
            return True
        else:
            ipv4_socket.close()
            return False
            
        
        


