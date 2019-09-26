from struct import pack, unpack
import sys
handshake_format = ">B19sQ20s20s"
bitfield_format = ">LB"
def make_bitfield_format(size):
    size -= 33 #size of >
    size -= 5

def make_handshake(info_hash, peer_id):
    pstrlen = 19
    pstr = b"BitTorrent protocol"
    reserved = 0
    # peer_id is already in bytes
    message = pack(handshake_format, pstrlen, pstr, reserved, info_hash, peer_id)
    #print("Message:", message)
    #print("decoded message3:", unpack(handshake_format, message))
    return message


def handshake(soc, info_hash, peer_id, num_pieces):
    global handshake_format
    h = handshake_format
    handshake = make_handshake(info_hash, peer_id)
    try:
        soc.send(handshake)
        print(soc, "Handshaking sent")
        shake = soc.recv(2048)
        print(soc, "shake: ", shake)
        length = sys.getsizeof(shake)
        print(soc, "shake type", length)
        '''#cases:
            #101:       Handshake
            #106:       Handshake+Bitfield_code
            #106+len:   Handshake+Bitfield_code+Bitfield   #len = num_pieces/8
            #106+len+5: Handshake+Bitfield_code+Bitfield+choke/unchoke
        '''
        if length == 101 :
            print(soc, "decoded shake:", unpack(h, shake))
        elif length == 106 :
            h += "LB"
            print(soc, "decoded shake:", unpack(h, shake))
        elif length == 106 + num_pieces:
            h += "LB"
            i = num_pieces
            while i > 0:
                h += "B"
                i -= 1
            print(soc, "decoded shake:", unpack(h, shake))
        elif length == 111 + num_pieces:
            h += "LB"
            i = num_pieces
            while i > 0:
                h += "B"
                i -= 1
            h += "LB"
            print(soc, "decoded shake:", unpack(h, shake))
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