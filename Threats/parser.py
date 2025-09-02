import struct
import socket
from   packet       import IPv4Header

def parse_ipv4_header(ip_header : bytearray, packet : IPv4Header):

    packet.version         = ip_header[0 : 0]
    packet.hdr_lenght      = ip_header[1 : 1]
    packet.type_of_service = ip_header[1 : 2]
    packet.total_lenght    = ip_header[2 : 4]
    packet.identification  = ip_header[4 : 6]
    packet.flags           = ip_header[6 : 7]
    packet.fragment_offset = ip_header[7 : 8]
    packet.ttl             = ip_header[8 : 9]
    packet.protocol        = ip_header[9 : 10]
    packet.header_checksum = ip_header[10 : 12]
    packet.src_ip          = ip_header[12 : 16]
    packet.dst_ip          = ip_header[16 : 20]
   
    return



if __name__ == "__main__":
    pass
    
    
    
    
