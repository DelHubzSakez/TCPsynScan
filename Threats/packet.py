import struct

class IPv4Header:
    
    def __init__(self,
                 version         = None | bytearray,
                 header_lenght   = None | bytearray,
                 type_of_service = None | bytearray,
                 total_lenght    = None | bytearray,
                 identifiction   = None | bytearray,
                 flags           = None | bytearray,
                 fragment_offset = None | bytearray,
                 time_to_live    = None | bytearray,
                 protocol        = None | bytearray,
                 header_checksum = None | bytearray,
                 src_ip          = None | bytearray,
                 src_port        = None | bytearray,
                 dst_ip          = None | bytearray,
                 dst_port        = None | bytearray,
                 ):
        
        self.version         = version
        self.hdr_lenght      = header_lenght
        self.type_of_service = type_of_service
        self.total_lenght    = total_lenght
        self.identification  = identifiction
        self.flags           = flags
        self.fragment_offset = fragment_offset
        self.ttl             = time_to_live
        self.protocol        = protocol
        self.header_checksum = header_checksum
        
        self.src_ip          = src_ip
        self.dst_ip          = dst_ip

        self.src_port = src_port
        self.dst_port = dst_port

    
    

        





        
        