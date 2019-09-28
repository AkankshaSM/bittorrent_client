from peer_info import *
from struct import pack, unpack
import sys

bitfield_format = ">LB"
CHOKE = 0
UNCHOKE = 1
INTERESTED = 2
NOT_INTERESTED = 3
HAVE = 4
BITFIELD = 5
REQUEST = 6
PIECES = 7
CANCEL = 8
PORT = 9

def make_handshake(information_bucket):
    # peer_id is already in bytes
    message = pack(information_bucket.handshake_format, information_bucket.pstrlen, information_bucket.pstr, information_bucket.reserved, information_bucket.info_hash, information_bucket.peer_id)
    print(message)
    print(unpack(information_bucket.handshake_format, message))
    return message

def check_handshake(information_bucket, message):
    if(message[0] == information_bucket.pstrlen and message[1] == information_bucket.pstr and message[3] == information_bucket.info_hash):
        information_bucket.opponent_peer_id = message[4]
        return 1
    else:
        return 0

def handshake(soc, info_hash, peer_id, num_pieces, pieces:[]):
    information_bucket = peer_info(info_hash, peer_id, num_pieces)
    handshake = make_handshake(information_bucket)
    soc.send(handshake)
    messages = soc.recv(2048)
    # initially handshake is received
    information_bucket.handshake_done = check_handshake(information_bucket, messages[0:68])
    if information_bucket.handshake_done == 0:
        raise ValueError("Invalid handshake")
    messages = messages[68:]
    messages = messages.append(soc.recv(2048))
    messages = check_message(information_bucket, messages, pieces)
    #messages = messages[:]


def check_message(information_bucket, message, pieces):
    length = unpack(information_bucket.message_format, message[0:4])
    length = length[0]
    message = message[4:]
    if length == 0:
        # keep-alive message
        return message
    else:   #else length != 0
        ID = unpack(information_bucket.ID_format, message[0:1])
        message = message[1:]
        if ID == CHOKE:
            information_bucket.choke = 1
        elif ID == UNCHOKE:
            information_bucket.choke = 0
        elif ID == INTERESTED:
            information_bucket.interested = 1
        elif ID == NOT_INTERESTED:
            information_bucket.interested = 0
        elif ID == HAVE:
            index = unpack(information_bucket.have_format, message[0:4])
            index = index[0]
            pieces[index].frequency += 1
            pieces[index].peer_id_list.append(information_bucket.opponent_peer_id)
        elif ID == BITFIELD:
            if length - 1 == information_bucket.bitfield_length:
                # Store in piece manager
                bitfield = unpack(information_bucket.bitfield_format, message[0:length - 1])
                i = 0
                while i < length - 1:
                    if bitfield[i] > 0:
                        bits = bin(bitfield[i])[2:]
                        for j in range(8):
                            if bits[j] == 1:
                                pieces[8 * i + j].frequency += 1
                                pieces[8 * i + j].peer_id_list.append(information_bucket.opponent_peer_id)
                    i += 1
        elif ID == REQUEST:
            information_bucket.interested = 1
        elif ID == PIECES:
            information_bucket.interested = 1
        elif ID == CANCEL:
            information_bucket.interested = 1
        elif ID == PORT:
            information_bucket.interested = 1


    '''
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
        handshake = shake[0:68] # 1 + 19 + 8 + 20 + 20

        if length == 101 :
            message = unpack(information_bucket.handshake_format, shake)
            print(soc, information_bucket.handshake_format, "decoded shake:", message)
            information_bucket.handshake_done = check_handshake(message, information_bucket)
        elif length == 106 :
            information_bucket.handshake_format += "LB"
            print(soc, information_bucket.handshake_format, "decoded shake:", unpack(information_bucket.handshake_format, shake))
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
    '''return'''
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