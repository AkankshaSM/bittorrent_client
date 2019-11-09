from peer_info import *
from struct import pack, unpack
from piece_manager import piece_manager
from hashlib import sha1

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

NOT_REQUESTED = 0
DOWNLOADING = 1
DOWNLOADED = 2

def make_handshake(information_bucket):
    # peer_id is already in bytes
    message = pack(information_bucket.handshake_format, information_bucket.pstrlen, information_bucket.pstr, information_bucket.reserved, information_bucket.info_hash, information_bucket.peer_id)
    return message

def check_handshake(information_bucket, message):
    try:
        message = unpack(information_bucket.handshake_format, message)
        if(message[0] == information_bucket.pstrlen and message[1] == information_bucket.pstr and message[3] == information_bucket.info_hash):
            information_bucket.opponent_peer_id = message[4]
            return 1
    except Exception as e:
        print("in check_handshake", e)
        return 0

def handshake(soc, info_hash, peer_id, num_pieces, piece_bunch, pieces:[], progress, torrent_reader):
    bad_chars = [';', ':', '!', '*', '?', '/', '\\', '>', '<', ')', '(', '=', '_', '-', '.', ' ']
    banana = str(soc)
    for i in bad_chars:
        banana = banana.replace(i, '')
    sourceFile = open(banana + ".txt", 'a')
    raw_pieces = [b''] * num_pieces
    information_bucket = peer_info(info_hash, peer_id, num_pieces)
    handshake = make_handshake(information_bucket)
    alive = keep_alive()
    soc.send(handshake)
    print("handshake sent", file = sourceFile)
    messages = soc.recv(2048)
    soc.send(alive)
    while not messages:
        try:
            messages = soc.recv(2048)
        except Exception as e:
            pass
    print("message received", messages, file=sourceFile)
    # initially handshake is received
    information_bucket.handshake_done = check_handshake(information_bucket, messages[0:68])
    if information_bucket.handshake_done == 0:
        raise ValueError("Invalid handshake", messages)
    messages = messages[68:]
    # Bitfield
    messages += soc.recv(2048)
    # Unchoke/Choke
    messages += soc.recv(2048)
    soc.send(alive)
    print("message received 2", messages, file=sourceFile)
    # Draining out messages 
    while len(messages):
        messages, raw_pieces = check_message(information_bucket, messages, pieces, raw_pieces, sourceFile)
    if information_bucket.choke == 0:
        in_f = interested(information_bucket)
        soc.send(in_f)
    while True:
        # Draining out messages
        while len(messages):
            messages, raw_pieces = check_message(information_bucket, messages, pieces, raw_pieces, sourceFile)
        if information_bucket.choke == 0:
            a = piece_manager(torrent_reader)
            rarest_piece = a.rarest_first(pieces, information_bucket.opponent_peer_id)
            if rarest_piece:
                if rarest_piece.last_block_size == 0:
                    i = rarest_piece.num_blocks
                else:
                    i = rarest_piece.num_blocks - 1
                begin = 0
                length = 2 ** 14
                requested_length = length + 9
                while i:
                    req = request_message(information_bucket, rarest_piece.piece_id, begin)
                    soc.send(req)
                    print("Requesting...", req, file=sourceFile)
                    puff = soc.recv(2048)
                    # If peer gives nothing... break
                    if(len(puff) == 0):
                        print("no reply", file=sourceFile)
                        break
                    while len(puff) < requested_length:
                        puff += soc.recv(2048)
                    #print("block received:", puff, file=sourceFile)
                    messages += puff
                    messages, raw_pieces = check_message(information_bucket, messages, pieces, raw_pieces, sourceFile)
                    begin += length
                    i -= 1
                if rarest_piece.last_block_size > 0:
                    req = request_message(information_bucket, rarest_piece.piece_id, begin, rarest_piece.last_block_size)
                    soc.send(req)
                    requested_length = rarest_piece.last_block_size
                    print("Requesting...", req, file=sourceFile)
                    #messages = messages[:]
                    puff = soc.recv(2048)
                    # If peer gives nothing... break
                    if (len(puff) == 0):
                        print("no reply", file=sourceFile)
                        break
                    while len(puff) < requested_length:
                        puff += soc.recv(2048)
                    #print("block received:", puff, file=sourceFile)
                    messages += puff
                    print("after req", messages, file = sourceFile)
                piece_hash = sha1(raw_pieces[rarest_piece.piece_id]).digest()
                print("Received piece hash:", piece_hash, file=sourceFile)
                print("Actual hash:", rarest_piece.piece_hash, file=sourceFile)
                print("Equal::", piece_hash == rarest_piece.piece_hash, file=sourceFile)
                if piece_hash == rarest_piece.piece_hash:
                    # Writing one entire piece at a time
                    print("Ya, ill save it", file=sourceFile)
                    # Piece bunch is an object which has global piece data and file division data
                    piece_bunch.write_piece_on_disk(raw_pieces[rarest_piece.piece_id], rarest_piece.piece_id, sourceFile)
                    # Erasing piece from buffer
                    raw_pieces[rarest_piece.piece_id] = b''
                    rarest_piece.status = DOWNLOADED
                    n = progress.get()
                    n += 1
                    progress.set(n)
                    print("Progress Made")
                else:
                    rarest_piece.status = NOT_REQUESTED
                    print("Error while writing to file", file=sourceFile)
            else:
                print("No piece remaining to be downloaded", file=sourceFile)
                break


def check_message(information_bucket, message, pieces, raw_pieces, sourceFile):
    length = unpack(information_bucket.message_format, message[0:4])
    length = length[0]
    message = message[4:]
    if length == 0:
        # keep-alive message
        print("Keep-Alive message received", file=sourceFile)
        return message, pieces
    else:   #else length != 0
        ID = unpack(information_bucket.ID_format, message[0:1])
        ID = ID[0]
        length = length - 1
        message = message[1:]
        if ID == CHOKE:
            information_bucket.choke = 1
            print("Length = ", length + 1, "message cut", message, "ID", ID, "choke set", information_bucket.choke, file = sourceFile)
        elif ID == UNCHOKE:
            information_bucket.choke = 0
            print("Length = ", length + 1, "message cut", message, "ID", ID, "choke set", information_bucket.choke, file = sourceFile)
        elif ID == INTERESTED:
            information_bucket.interested = 1
            print("Length = ", length + 1, "message cut", message, "ID", ID, "interested set", information_bucket.interested, file = sourceFile)
        elif ID == NOT_INTERESTED:
            information_bucket.interested = 0
            print("Length = ", length + 1, "message cut", message, "ID", ID, "interested set", information_bucket.interested, file = sourceFile)
        elif ID == HAVE:
            index = unpack(information_bucket.have_format, message[0:length])
            index = index[0]
            pieces[index].frequency += 1
            pieces[index].peer_id_list.append(information_bucket.opponent_peer_id)
            message = message[length:]
            print("Have message index = ", index, "length(4) = ", length, "message(cut) = ", message, "have set: freuency peer_ID list", pieces[index].frequency, pieces[index].peer_id_list.append(information_bucket.opponent_peer_id), file = sourceFile)
        elif ID == BITFIELD:
            print("information_bucket.bitfield_length:", information_bucket.bitfield_length, file=sourceFile)
            if length == information_bucket.bitfield_length:
                # Store in piece manager
                bitfield = unpack(information_bucket.bitfield_format, message[0:length])
                i = 0
                while i < length:
                    if bitfield[i] > 0:
                        bits = bin(bitfield[i])[2:]
                        # bin() ignores 0 in MSB
                        if (len(bits) < 8):
                            bit_len = len(bits)
                            bit = ''
                            while (bit_len < 8):
                                bit += '0'
                                bit_len += 1
                            bits = bit + bits
                        j = 0
                        for j in range(8):
                            if bits[j] == '1':
                                pieces[8 * i + j].frequency += 1
                                pieces[8 * i + j].peer_id_list.append(information_bucket.opponent_peer_id)
                    i += 1
                message = message[length:]
                print("bitfield unpacked", bitfield, "cut message", message, file=sourceFile)
        elif ID == REQUEST:
            information_bucket.interested = 1
        elif ID == PIECES:
            index, begin = unpack(information_bucket.pieces_format, message[0:8])
            message = message[8:]
            data = message[0:length - 8]
            raw_pieces[index] += data
            message = message[length - 8:]
            print("Length:", length - 8, "index ", index, "begin ", begin, file=sourceFile)
        elif ID == CANCEL:
            information_bucket.interested = 1
        elif ID == PORT:
            information_bucket.interested = 1
    return message, raw_pieces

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

def request_message(information_bucket, index, begin, length = 2 ** 14):
    request_message = pack(information_bucket.request_format, 13, 6, index, begin, length)
    return request_message



def bitfield(soc):
    pass