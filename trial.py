piece = b''


def ok():
    global piece
    check(b'aa')
    check(b'bb')
    print(piece)
    check(b'cc')
    print(piece)
    piece = b''
    check(b'dd')
    print(piece)
def check(a):
    global piece
    piece += a

ok()
