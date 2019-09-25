def make_handshake(info_hash, peer_id):
    pstrlen = 19
    pstr = "BitTorrent protocol"
    reserved = 0
    # peer_id is already in bytes
    message = chr(pstrlen).encode() + pstr.encode() + (8*chr(reserved)).encode() + info_hash + peer_id
    print("Message:", message)
    return message


def handshake(soc, info_hash, peer_id):
    handshake = make_handshake(info_hash, peer_id)
    try:
        soc.send(handshake)
        print("Handshaking sent")
        shake = soc.recv(2048)
        print("shake: ", shake)
    except Exception as e:
        print("Cannot handshake with the peer", e)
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
