"""Extension renumbering for FNaF 4 data (used by build_data.py)."""
import struct
from ccn import read_ois

EXPR_PARAMS = {15, 22, 23, 27, 28, 45, 46, 52, 53, 54, 59, 62, 63}
# extension id -> type number the Vita player expects
FNAF3_IDS = {'INI0': 33, 'AnDp': 40, '+SOi': 41, 'RdnA': 35, 'IPT\x00': 42, 'LAYR': 43, 'iOS0': 36, 'AnX0': 44, 'SAM2': 37}


def ext_ids(d, oi_pos):
    return {o['type']: bytes(d[o['off'] + 46:o['off'] + 50])[::-1].decode('latin1')
            for o in read_ois(bytes(d), oi_pos).values() if o['type'] >= 32}


def remap(data, oi_pos):
    """FNaF 4 numbers its extensions differently from the player (which uses FNaF 3's numbering)."""
    d = bytearray(data)
    ids = ext_ids(d, oi_pos)
    m = {t: FNAF3_IDS[i] for t, i in ids.items() if i in FNAF3_IDS and FNAF3_IDS[i] != t}
    stats = {'hdr': 0, 'cond': 0, 'act': 0, 'tok': 0, 'objparam': 0, 'pos': 0}

    def fix16(off, key):
        v = struct.unpack_from('<h', d, off)[0]
        if v in m:
            struct.pack_into('<h', d, off, m[v]); stats[key] += 1

    def walk_chunks(o, end, cb, stop=True):
        while o < end - 7:
            cid, fl, sz = struct.unpack_from('<HHI', d, o)
            cb(cid, fl, o + 8, sz)
            o += 8 + sz
            if cid == 0x7f7f and stop:
                break

    def do_params(p, n):
        for _ in range(n):
            sz, code = struct.unpack_from('<hh', d, p)
            q = p + 4
            if code == 1:
                fix16(q + 4, 'objparam')
            elif code in (16, 9):
                fix16(q + 16, 'pos')  # typeParent
            elif code in EXPR_PARAMS:
                o = q + 2
                while o + 6 <= p + sz:
                    t, num, tsz = struct.unpack_from('<hhh', d, o)
                    if t == 0 and num == 0:
                        break
                    fix16(o, 'tok')
                    if tsz < 6:
                        break
                    o += tsz
            p += sz

    def do_events(base, size):
        i = d.find(b'ERev', base, base + size)
        evsz, cnt = struct.unpack_from('<II', d, i + 4)
        o = i + 12; end = o + evsz
        while o < end - 2:
            s = -struct.unpack_from('<h', d, o)[0]
            if s <= 0:
                break
            nc, na = d[o + 2], d[o + 3]
            p = o + 16
            for _ in range(nc):
                sz = struct.unpack_from('<h', d, p)[0]
                fix16(p + 2, 'cond')
                do_params(p + 16, d[p + 12])
                p += sz
            for _ in range(na):
                sz = struct.unpack_from('<h', d, p)[0]
                fix16(p + 2, 'act')
                do_params(p + 14, d[p + 12])
                p += sz
            assert p == o + s
            o += s

    def top(cid, fl, o, sz):
        if cid == 0x2229:
            def item(c2, f2, p, s2):
                if c2 == 0x4444:
                    fix16(p + 2, 'hdr')
            walk_chunks(o + 4, o + sz, item, stop=False)
        elif cid == 0x3333:
            def fr(c2, f2, p, s2):
                if c2 == 0x333d:
                    assert f2 == 0
                    do_events(p, s2)
            walk_chunks(o, o + sz, fr)
    walk_chunks(0x10, len(d), top)
    return bytes(d)


