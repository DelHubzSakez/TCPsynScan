import socket
import struct
import threading
import sys
from packet_sniff import sniff_packets

def scan_ports(target_ipv4: str, start_port: int, end_port: int, open_ports : list[int], packet_list : list):
    
    port_range       : range                  = range(start_port,end_port)
    
    for port in port_range:
        
        tcp_socket = socket.socket(socket.AF_INET ,
                                    socket.SOCK_STREAM)
        
        tcp_socket.settimeout(0.25)
        
        connection  = tcp_socket.connect_ex((target_ipv4, port))

        if connection == 0:
            print(f"Port {port} is Open.")
            open_ports.append(port)
            tcp_socket.close
        else:
            tcp_socket.close

def parallel_scan(
        target_ipv4: str,
        start_port : int,
        end_port   : int,
        max_threads: int
        ):

    open_ports        : list[int]              = [] 
    packet_list       : list                   = []
    
    parallel_help(target_ipv4,
                  start_port,
                  end_port,
                  open_ports)
    
    if open_ports:
        
        print("Open Ports:", sorted(open_ports))
    
    else:
    
        print("No open ports found.") 

    print("Scan is Finished")  

def parallel_help(target_ipv4 : str, start_port : int, end_port : int, open_ports : list[int]):
    
    max_threads       : int                    = 500
    threads_list      : list[threading.Thread] = []
    threads_loop_range: range                  = range(max_threads - 1)
    port_ranges_lists : list[tuple]            = []
    step              : int                    = (end_port - start_port) // max_threads
    
    for i in threads_loop_range:
        thread : threading.Thread = threading.Thread(
            target= scan_ports,
            args= (
                target_ipv4,
                start_port + step * i,
                start_port + step * (1 + i),
                open_ports
            )
        )
        
        threads_list.append(thread)
    
    for thread in threads_list:
        thread.start()

    for thread in threads_list:
        thread.join()



if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Please: python3 {sys.argv[0]} <target_ip>")
        sys.exit(1)
    
    target_ip = sys.argv[1]
    parallel_scan(target_ip, 20, 65500, 500)
    

















""""
class PortScanner:
    def __init__(self, target, port_range):
        self.target     : str   = target
        self.port_range : tuple = port_range
        self.open_ports : list[]  = [] 
        threads         : list[threading.Thread]  = [] 
        
        for port in range(port_range[0], port_range[1] + 1):
            pass 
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
            
    """
        


