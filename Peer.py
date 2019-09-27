from peer_info import *
from struct import pack, unpack
import sys
bitfield_format = ">LB"

def make_bitfield_format(size):
    size -= 33 #size of >
    size -= 5

def make_handshake(information_bucket):
    # peer_id is already in bytes
    message = pack(information_bucket.handshake_format, information_bucket.pstrlen, information_bucket.pstr, information_bucket.reserved, information_bucket.info_hash, information_bucket.peer_id)
    print(unpack(information_bucket.handshake_format, message))
    return message

def check_handshake(message, information_bucket):
    if(message[0] == information_bucket.pstrlen and message[1] == information_bucket.pstr and message[2] == information_bucket.reserved and message[3] == information_bucket.info_hash):
        information_bucket.opponent_peer_id = message[4]
        return 1
    else:
        return 0

def handshake(soc, info_hash, peer_id, num_pieces):
    information_bucket = peer_info(info_hash, peer_id, num_pieces)
    handshake = make_handshake(information_bucket)
    try:
        soc.send(handshake)
        shake = soc.recv(2048)
        length = sys.getsizeof(shake)
        print(soc, "shake type", length, "shake: ", shake)
        '''#cases:
            #101:       Handshake
            #106:       Handshake+Bitfield_code
            #106+len:   Handshake+Bitfield_code+Bitfield   #len = num_pieces/8
            #106+len+5: Handshake+Bitfield_code+Bitfield+choke/unchoke
            #111:       Handshake+choke/unchoke
        '''
        if length == 101 :
            message = unpack(information_bucket.handshake_format, shake)
            print(soc, information_bucket.handshake_format, "decoded shake:", message)
            information_bucket.handshake_done = check_handshake(message, information_bucket)
        elif length == 106 :
            information_bucket.handshake_format += "LB"
            print(soc, h, "decoded shake:", unpack(h, shake))
        elif length == 106 + information_bucket.bitfield_length:
            information_bucket.handshake_format += "LB"
            i = information_bucket.bitfield_length
            while i > 0:
                information_bucket.handshake_format += "B"
                i -= 1
            print(soc, information_bucket.handshake_format, "decoded shake:", unpack(information_bucket.handshake_format, shake))
        elif length == 111 + information_bucket.bitfield_length:
            information_bucket.handshake_format += "LB"
            i = information_bucket.bitfield_length
            while i > 0:
                information_bucket.handshake_format += "B"
                i -= 1
            information_bucket.handshake_format += "LB"
            print(soc, information_bucket.handshake_format, "decoded shake:", unpack(information_bucket.handshake_format, shake))
    except Exception as e:
        print(soc, "Cannot handshake with the peer", e)
    '''
    while(1):
        shake = soc.recv(2048)
        print(soc, "new_message is:", shake)
        #bitfield_format will change
        #make_bitfield_format(sys.getsizeof(shake))
        length, ID = unpack(">BL", shake)
        print(soc, "length = ", length, "ID = ", ID)
        '''
    return

# after every 2 minutes
def keep_alive(soc):
    keep_alive = 0
    keep_alive = (4*chr(keep_alive)).encode()
    try:
        soc.send(keep_alive)
        print("keep alive sent")
    except Exception as e:
        print("Keep alive failed!", e)
    return


def interested(soc):
    interested_id = 2
    length = 1
    message = (3*chr(0)).encode() + (chr(length)).encode() + (chr(interested_id)).encode()
    try:
        soc.send(message)
        print("interested sent")
    except Exception as e:
        print("interested failed!", e)
    return

def bitfield(soc):
    pass