from peer_info import *
from struct import pack, unpack
from piece_manager import *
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
    print(unpack(information_bucket.handshake_format, message))
    return message

def check_handshake(information_bucket, message):
    try:
        print("message received == ", message)
        message = unpack(information_bucket.handshake_format, message)
        print("message received unoacked == ", message)
        if(message[0] == information_bucket.pstrlen and message[1] == information_bucket.pstr and message[3] == information_bucket.info_hash):
            information_bucket.opponent_peer_id = message[4]
            print("oponent ID", information_bucket.opponent_peer_id)
            return 1
    except Exception as e:
        print("in check_handshake", e)
        return 0

def handshake(soc, info_hash, peer_id, num_pieces, pieces:[]):
    information_bucket = peer_info(info_hash, peer_id, num_pieces)
    handshake = make_handshake(information_bucket)
    alive = keep_alive()
    soc.send(handshake)
    messages = soc.recv(2048)
    soc.send(alive)
    while not messages:
        messages = soc.recv(2048)

    # initially handshake is received
    print("message received:", messages)
    information_bucket.handshake_done = check_handshake(information_bucket, messages[0:68])
    if information_bucket.handshake_done == 0:
        raise ValueError("Invalid handshake", messages)
    messages = messages[68:]
    print("Second time received message:", messages)
    while True:
        messages += soc.recv(2048)
        while not messages:
            messages += soc.recv(2048)
        soc.send(alive)
        print("Appended Second time received message:", messages)
        messages = check_message(information_bucket, messages, pieces)
        if information_bucket.choke == 0:
            in_f = interested(information_bucket)
            soc.send(in_f)
            print("interesed message sent:", in_f)
            a = piece_manager()
            rarest_piece = a.rarest_first(pieces, information_bucket.opponent_peer_id)
            if rarest_piece:
                print(rarest_piece.piece_id)
                i = rarest_piece.num_blocks - 1
                begin = 0
                length = 2 ** 14
                while i:
                    req = request_message(information_bucket, rarest_piece.piece_id, begin, length)
                    soc.send(req)
                    begin += length
                    i -= 1
                req = request_message(information_bucket, rarest_piece.piece_id, begin, rarest_piece.piece_size % length)

                #messages = messages[:]
                messages += soc.recv(2048)
                print(req, "message", messages)
                messages = check_message(information_bucket, messages, pieces)

def check_message(information_bucket, message, pieces):
    length = unpack(information_bucket.message_format, message[0:4])
    length = length[0]
    message = message[4:]
    if length == 0:
        # keep-alive message
        return message
    else:   #else length != 0
        ID = unpack(information_bucket.ID_format, message[0:1])
        ID = ID[0]
        print("Length = ", length, "message cut", message, "ID", ID)
        message = message[1:]
        if ID == CHOKE:
            information_bucket.choke = 1
            print("choke set", information_bucket.choke)
        elif ID == UNCHOKE:
            information_bucket.choke = 0
            print("unchoke set", information_bucket.choke)
        elif ID == INTERESTED:
            information_bucket.interested = 1
            print("interested set", information_bucket.interested)
        elif ID == NOT_INTERESTED:
            information_bucket.interested = 0
            print("not interested set", information_bucket.interested)
        elif ID == HAVE:
            index = unpack(information_bucket.have_format, message[0:4])
            index = index[0]
            pieces[index].frequency += 1
            pieces[index].peer_id_list.append(information_bucket.opponent_peer_id)
            message = message[4:]
            print("have set: freuency peer_ID list", pieces[index].frequency, pieces[index].peer_id_list.append(information_bucket.opponent_peer_id))
        elif ID == BITFIELD:
            if length - 1 == information_bucket.bitfield_length:
                # Store in piece manager
                bitfield = unpack(information_bucket.bitfield_format, message[0:length - 1])
                print("bitfield unpacked", bitfield)
                i = 0
                while i < length - 1:
                    if bitfield[i] > 0:
                        bits = bin(bitfield[i])[2:]
                        j = 0
                        for j in range(8):
                            if bits[j] == '1':
                                pieces[8 * i + j].frequency += 1
                                pieces[8 * i + j].peer_id_list.append(information_bucket.opponent_peer_id)
                                #print(8 * i + j, ":bitfield set: freuency peer_ID list", pieces[8 * i + j].frequency, pieces[8 * i + j].peer_id_list)
                    i += 1
                message = message[length - 1:]
                #print("bitfield set: freuency peer_ID list", pieces[3].frequency, pieces[3].peer_id_list.append(information_bucket.opponent_peer_id))
        elif ID == REQUEST:
            information_bucket.interested = 1
        elif ID == PIECES:
            index, begin, length = unpack(">LBLLL", message[0:17])
            print("Data::", message)
            message = message[17:]

        elif ID == CANCEL:
            information_bucket.interested = 1
        elif ID == PORT:
            information_bucket.interested = 1
    return message

    '''
    try:
        soc.send(handshake)
        shake = soc.recv(2048)
        length = sys.getsizeof(shake)
        print(soc, "shake type", length, "shake: ", shake)
        #cases:
            #101:       Handshake
            #106:       Handshake+Bitfield_code
            #106+len:   Handshake+Bitfield_code+Bitfield   #len = num_pieces/8
            #106+len+5: Handshake+Bitfield_code+Bitfield+choke/unchoke
            #111:       Handshake+choke/unchoke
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
    
    while(1):
        shake = soc.recv(2048)
        print(soc, "new_message is:", shake)
        #bitfield_format will change
        #make_bitfield_format(sys.getsizeof(shake))
        length, ID = unpack(">BL", shake)
        print(soc, "length = ", length, "ID = ", ID)
    '''
    #return
# after every 2 minutes
def keep_alive():
    keep_alive = 0
    keep_alive = pack(">L", keep_alive)
    return keep_alive

def interested(information_bucket):
    i_message = pack(information_bucket.i_format, 1, 2)
    return i_message

def request_message(information_bucket, index, begin, length):
    request_message = pack(information_bucket.request_format, 13, 6, index, begin, length)
    return request_message



def bitfield(soc):
    pass