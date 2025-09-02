import struct
import socket
import binascii
from   packet import IPv4Header
from   parser import parse_ipv4_header

def sniff_packets(target_ip, packet_list):

    raw_socket = socket.socket(socket.PF_PACKET, socket.SOCK_RAW, socket.htons(0x0800))
    
    ipv4_packet_byte_arr = raw_socket.recvfrom(2048)[0] 

    ipv4_packet_t = IPv4Header()

    parse_ipv4_header(ipv4_packet_byte_arr[14 : 34], ipv4_packet_t)
    
    eth_hdr = struct.unpack("!6s6s2s", ipv4_packet_byte_arr[0:14])

    
    ip_hdr = struct.unpack("!12s4s4s", ipv4_packet_byte_arr[14:34])
    src_ip = socket.inet_ntoa(ip_hdr[1])
    dst_ip = socket.inet_ntoa(ip_hdr[2])

    
    tcp_hdr = struct.unpack("!HH16s", ipv4_packet_byte_arr[34:54])
    src_port = tcp_hdr[0]
    dst_port = tcp_hdr[1]

    
    if src_ip == target_ip or dst_ip == target_ip:

        packet_list.append((src_ip, src_port, dst_ip, dst_port))
        
        print(f"[Packet] {src_ip}:{src_port} -> {dst_ip}:{dst_port}")

    
    raw_socket.close()

if __name__ == "__main__":
    sniff_packets(target_ip= "127.0.0.1", packet_list= [])