"""Generators for chapters 36 to 41."""
from .core import *
from collections import deque
from itertools import product, combinations

NAMES = ["Ana", "Ben", "Cy", "Dee", "Eli", "Fay"]


# ================================================================ 36 file systems and storage
@gen(36, "Inode capacity")
def ino_max_blocks(r):
    B = r.choice([1024, 2048, 4096, 8192])
    a = r.choice([4, 8])
    d = r.choice([6, 8, 10, 12, 14])
    lev = r.choice([1, 2])
    p = B // a
    tot = d + sum(p ** k for k in range(1, lev + 1))
    names = "one single indirect pointer" + (" and one double indirect pointer" if lev == 2 else "")
    return Q(f"An inode has {d} direct pointers, {names}. Blocks are {B} bytes and each pointer is {a} bytes. How many data blocks can the largest file have?",
             ansint(tot), [f"Pointers per block: {B} / {a} = {p}.", f"Single indirect: {p} blocks." + (f" Double indirect: {p} × {p} = {p*p} blocks." if lev == 2 else ""), f"Total: {d} + {p}" + (f" + {p*p}" if lev == 2 else "") + f" = {tot} blocks."], marks=3)


@gen(36, "Inode lookups")
def ino_which_pointer(r):
    B, a, d = r.choice([1024, 4096]), 4, r.choice([10, 12])
    p = B // a
    kind = r.choice([0, 1, 2])
    blk = r.randrange(0, d) if kind == 0 else r.randrange(d, d + p) if kind == 1 else r.randrange(d + p, d + p + p * p)
    off = blk * B + r.randrange(B)
    n = kind + 1
    how = ["a direct pointer", "the single indirect pointer", "the double indirect pointer"][kind]
    return Q(f"Blocks are {B} bytes, pointers are {a} bytes, and an inode has {d} direct pointers, then one single and one double indirect pointer. The inode is already in memory and nothing else is cached. How many disk blocks must be read to fetch the byte at offset {off} of the file (count the data block)?",
             ansint(n), [f"Block number within the file: {off} // {B} = {blk}.", f"Blocks 0 to {d-1} are direct, {d} to {d+p-1} are single indirect, and later ones are double indirect.", f"Block {blk} is reached through {how}, so {n} block read{'s' if n > 1 else ''} are needed: {n}." if n > 1 else f"Block {blk} is reached through {how}, so 1 block is read."], marks=3)


@gen(36, "FAT chains")
def fat_chain(r):
    n = r.choice([4, 5, 6])
    ids = r.sample(range(2, 24), n + 3)
    ch, other = ids[:n], ids[n:]
    fat = {ch[i]: ch[i + 1] for i in range(n - 1)}
    fat[ch[-1]] = -1
    fat[other[0]], fat[other[1]], fat[other[2]] = other[1], other[2], -1
    tab = "`" + str({k: fat[k] for k in sorted(fat)}) + "`"
    return Q(f"Part of a file allocation table is {tab}, where each entry gives the next cluster and -1 marks the end of a file. A file starts at cluster {ch[0]}. List its clusters in order.",
             ansseq(ch), [f"Start at cluster {ch[0]}.", *[f"The entry for {ch[i]} is {ch[i+1]}." for i in range(n - 1)], f"The entry for {ch[-1]} is -1, so the file is " + ", ".join(map(str, ch)) + "."], marks=2)


@gen(36, "Disk access time")
def disk_access(r):
    rpm = r.choice([5400, 6000, 7200, 10000, 12000, 15000])
    seek = r.choice([3, 4, 5, 6, 8, 9, 10])
    rate, size = r.choice([100, 125, 160, 200, 250]), r.choice([4, 8, 64, 500, 1000, 2000])
    rot = 60000 / rpm / 2
    tr = size * 1000 / (rate * 1e6) * 1000
    t = seek + rot + tr
    return Q(f"A hard disk spins at {rpm} RPM with an average seek time of {seek} ms and a transfer rate of {rate} MB/s. Find the average time in ms to read one random block of {size} kB. (1 kB = 1000 bytes, 1 MB = 1000000 bytes.)",
             ansnum(t, unit="ms"), [f"One revolution takes 60000 / {rpm} = {fmt(60000/rpm, 4)} ms, so the average rotational delay is {fmt(rot, 4)} ms.", f"Transfer: {size * 1000} / {rate * 1000000} s = {fmt(tr, 4)} ms.", f"Total: {seek} + {fmt(rot, 4)} + {fmt(tr, 4)} = {fmt(t, 4)} ms."], marks=3)


@gen(36, "Disk scheduling")
def disk_sched(r):
    h = r.randrange(40, 160)
    req = r.sample([x for x in range(0, 200) if x != h], 6)
    pol = r.choice(["FCFS", "SSTF", "LOOK"])
    if pol == "FCFS":
        order = req[:]
        rule = "in order of arrival (FCFS)"
    elif pol == "SSTF":
        left, cur, order = req[:], h, []
        while left:
            ds = sorted(abs(x - cur) for x in left)
            if len(ds) > 1 and ds[0] == ds[1]:
                return None
            cur = min(left, key=lambda x: abs(x - cur))
            left.remove(cur)
            order.append(cur)
        rule = "with shortest seek time first (SSTF)"
    else:
        up = sorted(x for x in req if x > h)
        dn = sorted((x for x in req if x < h), reverse=True)
        if not up or not dn:
            return None
        order = up + dn
        rule = "by the lift algorithm, first moving towards higher tracks and turning round at the last request in each direction (not at the edge of the disk)"
    seq = [h] + order
    tot = sum(abs(a - b) for a, b in zip(seq, seq[1:]))
    if r.random() < .5:
        return Q(f"The disk head is at track {h}. Requests arrive in this order: {', '.join(map(str, req))}. They are served {rule}. How many tracks does the head cross in total?",
                 ansint(tot), ["Order of service: " + ", ".join(map(str, order)) + ".", "Moves: " + " + ".join(str(abs(a - b)) for a, b in zip(seq, seq[1:])) + ".", f"Total: {tot} tracks."], marks=3)
    return Q(f"The disk head is at track {h}. Requests arrive in this order: {', '.join(map(str, req))}. They are served {rule}. List the tracks in the order they are served.",
             ansseq(order), [f"Start at track {h}.", "Apply the rule at each step to choose the next request.", "Order: " + ", ".join(map(str, order)) + "."], marks=2)


@gen(36, "RAID capacity")
def raid_capacity(r):
    lev = r.choice([0, 1, 5, 6])
    n = r.choice([4, 6, 8, 10, 12])
    c = r.choice([2, 4, 6, 8, 10, 12, 16])
    u = {0: n, 1: n // 2, 5: n - 1, 6: n - 2}[lev]
    why = {0: "RAID 0 has no redundancy, so all the disks hold data.", 1: "Mirroring in pairs stores everything twice, so half the disks hold data.", 5: "RAID 5 uses one disk's worth of space for parity.", 6: "RAID 6 uses two disks' worth of space for check data."}[lev]
    nm = "RAID 1 (mirrored pairs)" if lev == 1 else f"RAID {lev}"
    return Q(f"{n} disks of {c} TB each are combined using {nm}. What is the usable capacity in TB?", ansint(u * c), [why, f"Data disks: {u}.", f"Capacity: {u} × {c} = {u*c} TB."], marks=2)


@gen(36, "RAID parity")
def raid_parity(r):
    w, k = r.choice([4, 6, 8]), r.choice([3, 4])
    D = [r.randrange(1, 2 ** w) for _ in range(k)]
    P = 0
    for d in D:
        P ^= d
    f = lambda x: format(x, f"0{w}b")
    if r.random() < .4:
        new = r.randrange(2 ** w)
        if new == D[0]:
            return None
        ans = P ^ D[0] ^ new
        return Q(f"In a RAID 5 stripe the old parity is `{f(P)}`. A data block changes from `{f(D[0])}` to `{f(new)}`. What is the new parity?",
                 ansbits(f(ans)), [f"New parity = old parity XOR old data XOR new data.", f"`{f(P)}` XOR `{f(D[0])}` = `{f(P ^ D[0])}`.", f"`{f(P ^ D[0])}` XOR `{f(new)}` = `{f(ans)}`."], marks=2)
    m = r.randrange(k)
    rest = [d for i, d in enumerate(D) if i != m]
    return Q(f"One disk in a RAID 5 array has failed. The surviving data blocks in a stripe are {', '.join('`' + f(d) + '`' for d in rest)} and the parity is `{f(P)}`. Find the missing block.",
             ansbits(f(D[m])), ["The missing block is the XOR of all the surviving blocks, including parity.", "Count the 1s in each column: an odd number gives 1 and an even number gives 0.", f"Missing block: `{f(D[m])}`."], marks=2)


@gen(36, "SSD write amplification")
def ssd_wa(r):
    if r.random() < .5:
        u = r.choice([50, 60, 70, 75, 80, 90, 40, 20])
        w = 1 / (1 - u / 100)
        return Q(f"Garbage collection on an SSD always reclaims blocks in which {u}% of the pages are still live. Using $W = 1/(1-u)$, find the write amplification.", ansnum(w), [f"$u = {u/100}$.", f"$W = 1/{fmt(1-u/100)}$ = {fmt(w, 4)}."], marks=2)
    host, extra = r.choice([100, 200, 400, 500, 800]), r.choice([50, 120, 300, 450, 600])
    w = (host + extra) / host
    return Q(f"A computer writes {host} GB to an SSD. Garbage collection copies a further {extra} GB inside the drive. What is the write amplification?", ansnum(w), [f"Written to flash: {host} + {extra} = {host+extra} GB.", f"Divide by the host writes: {host+extra} / {host} = {fmt(w, 4)}."], marks=2)


@gen(36, "Crash consistency")
def crash_mcq(r):
    parts = ["data block", "inode", "bitmap"]
    done = r.choice([(0,), (1,), (2,), (0, 1), (0, 2), (1, 2)])
    outcomes = {(0,): "No structure is inconsistent, but the new data is lost", (1,): "The inode points to a block holding old rubbish, and the bitmap says that block is free",
                (2,): "A block is marked as used but no file owns it", (0, 1): "The file reads correctly, but the bitmap says its new block is free",
                (0, 2): "A block holds the new data and is marked as used, but no file owns it", (1, 2): "The metadata is consistent, but the file contains rubbish in the new block"}
    fn = r.choice(["log.txt", "notes.md", "data.csv", "photo.raw", "todo.txt", "marks.csv"])
    wr = [v for k, v in outcomes.items() if k != done]
    r.shuffle(wr)
    return mcq(r, f"With no journal, a block is being appended to `{fn}`. This needs writes to the data block, the inode and the bitmap. The computer crashes when only the {' and the '.join(parts[i] for i in done)} had been written. What is the result?", outcomes[done], wr, "Check whether the inode points to the block, whether the bitmap marks it as used, and whether the new data arrived.")


# ================================================================ 37 TCP and UDP
@gen(37, "Sequence numbers")
def tcp_seq(r):
    x = r.randrange(100, 9000)
    sizes = [r.randrange(1, 15) * 100 for _ in range(r.choice([1, 2, 3]))]
    fin = r.random() < .3
    ack = x + 1 + sum(sizes) + fin
    return Q(f"A client opens a TCP connection with a SYN that has sequence number {x}. It then sends {len(sizes)} segment{'s' if len(sizes) > 1 else ''} with {', '.join(map(str, sizes))} bytes of data" + (", followed by a FIN with no data" if fin else "") + ". Everything arrives. What acknowledgement number does the server finally send?",
             ansint(ack), [f"The SYN uses one number, so data starts at {x+1}.", f"Data bytes: {' + '.join(map(str, sizes))} = {sum(sizes)}.", *(["The FIN uses one more number."] if fin else []), f"Next byte expected: {ack}."], marks=2)


@gen(37, "Cumulative acknowledgements")
def tcp_dupack(r):
    base, L = r.randrange(1, 60) * 100 + 1, r.choice([100, 200, 500, 1000])
    n = r.choice([5, 6, 7])
    lost = r.randrange(1, n - 1)
    acks = []
    for i in range(n):
        if i == lost:
            continue
        acks.append(base + L * (i + 1) if i < lost else base + L * lost)
    return Q(f"A TCP sender sends {n} segments of {L} bytes, the first with sequence number {base}. Segment number {lost+1} is lost and the others arrive in order. The receiver keeps out-of-order data and sends one ACK for each segment that arrives. List the acknowledgement numbers it sends.",
             ansseq(acks), [f"Segments start at {', '.join(str(base + L*i) for i in range(n))}.", f"Up to the loss, each ACK rises by {L}.", f"After the loss the receiver still wants byte {base + L*lost}, so it repeats that number.", "ACKs: " + ", ".join(map(str, acks)) + "."], marks=3)


@gen(37, "Bandwidth-delay product")
def bdp(r):
    R, rtt = r.choice([10, 20, 50, 100, 200, 400, 1000]), r.choice([10, 20, 30, 40, 60, 80, 100, 150, 200])
    v = R * 1e6 * rtt / 1000 / 8
    return Q(f"A path has a rate of {R} Mbit/s and a round-trip time of {rtt} ms. What window, in bytes, is needed to keep it full? (1 Mbit = 1000000 bits.)", ansint(round(v)), [f"Bits in flight: {R} × 1000000 × {rtt/1000} = {round(v*8)} bits.", f"Divide by 8: {round(v)} bytes."], marks=2)


@gen(37, "Window-limited throughput")
def win_tput(r):
    W, rtt, R = r.choice([8, 16, 32, 50, 64, 100, 128, 256, 500]) * 1000, r.choice([10, 20, 25, 40, 50, 80, 100, 160, 200]), r.choice([10, 50, 100, 1000])
    t = W * 8 / (rtt / 1000) / 1e6
    v = min(t, R)
    return Q(f"A TCP connection has a window of {W} bytes and a round-trip time of {rtt} ms on a path whose slowest link is {R} Mbit/s. With no loss and no header overhead, what is its maximum throughput in Mbit/s?", ansnum(v, unit="Mbit/s"),
             [f"Window in bits: {W} × 8 = {W*8}.", f"Per round trip: {W*8} / {rtt/1000} s = {fmt(t, 4)} Mbit/s.", f"The link allows {R} Mbit/s, so the {'window' if t < R else 'link'} is the limit: {fmt(v, 4)} Mbit/s."], marks=3)


@gen(37, "Link utilisation")
def utilisation(r):
    L, R, rtt = r.choice([500, 1000, 1250, 1500]), r.choice([1, 2, 5, 10, 100]), r.choice([10, 20, 30, 50, 100, 200])
    N = r.choice([1, 1, 4, 8, 10])
    tx = L * 8 / (R * 1e6) * 1000
    u = min(1, N * tx / (rtt + tx)) * 100
    name = "stop-and-wait" if N == 1 else f"a sliding window of {N} packets"
    return Q(f"Packets of {L} bytes are sent over a {R} Mbit/s link with a round-trip time of {rtt} ms, using {name}. The time to send ACKs is ignored and nothing is lost. What percentage of the time is the link busy? Use $U = N(L/R)/(RTT + L/R)$, up to 100%.",
             ansnum(u), [f"Sending time: {L*8} / {R*1000000} s = {fmt(tx, 4)} ms.", f"U = {N} × {fmt(tx, 4)} / ({rtt} + {fmt(tx, 4)}).", f"As a percentage: {fmt(u, 4)}."], marks=3)


@gen(37, "Congestion window")
def cwnd_trace(r):
    ss, loss, kind = r.choice([4, 8, 16]), None, r.choice(["timeout", "dup"])
    n1 = r.choice([5, 6, 7])
    c, tr, th = 1, [], ss
    for i in range(n1 + 4):
        tr.append(c)
        if i == n1 - 1:
            peak = c
            th = c // 2
            c = 1 if kind == "timeout" else th
        elif c < th:
            c = min(2 * c, th)
        else:
            c += 1
    if peak < 4 or peak % 2:
        return None
    ev = "a timeout occurs" if kind == "timeout" else "three duplicate ACKs arrive"
    return Q(f"A TCP Reno connection starts with `cwnd` = 1 and `ssthresh` = {ss} segments. In slow start `cwnd` doubles each round trip but does not go above `ssthresh`. After that it rises by 1 each round trip. At the end of round trip {n1}, {ev}. List `cwnd` for round trips 1 to {n1+4}. (After duplicate ACKs, `cwnd` continues from the new `ssthresh`. After a timeout it restarts at 1.)",
             ansseq(tr), ["Up to the loss: " + ", ".join(map(str, tr[:n1])) + ".", f"The new `ssthresh` is {peak} / 2 = {peak//2}, and `cwnd` becomes {tr[n1]}.", "After the loss: " + ", ".join(map(str, tr[n1:])) + ".", "Full list: " + ", ".join(map(str, tr)) + "."], marks=4)


@gen(37, "Timeout estimation")
def rto_update(r):
    s, v, m = r.choice([80, 100, 120, 160, 200]), r.choice([4, 8, 10, 12, 20]), r.choice([60, 72, 96, 120, 140, 152, 180, 200, 240])
    if s == m:
        return None
    v2 = .75 * v + .25 * abs(s - m)
    s2 = .875 * s + .125 * m
    rto = s2 + 4 * v2
    return Q(f"A TCP sender has SRTT = {s} ms and RTTVAR = {v} ms. A new sample of {m} ms arrives. Update RTTVAR first with $\\beta = 1/4$ (using the old SRTT), then SRTT with $\\alpha = 1/8$. What is the new RTO = SRTT + 4 × RTTVAR in ms, ignoring any minimum?",
             ansnum(rto, tol=0.003, unit="ms"), [f"RTTVAR = 0.75 × {v} + 0.25 × {abs(s-m)} = {fmt(v2, 5)} ms.", f"SRTT = 0.875 × {s} + 0.125 × {m} = {fmt(s2, 5)} ms.", f"RTO = {fmt(s2, 5)} + 4 × {fmt(v2, 5)} = {fmt(rto, 5)} ms."], marks=3)


@gen(37, "Choosing a transport")
def tcp_udp_mcq(r):
    tcp = ["downloading a software update", "sending an email", "copying a database backup", "logging in to a remote server's command line", "uploading a photo to a website over HTTP/2"]
    udp = ["a live voice call", "sending player positions 60 times a second in a game", "a DNS lookup with a short reply", "a live video call", "a sensor that sends a new reading every 100 ms, where only the newest matters"]
    if r.random() < .5:
        a = r.choice(tcp)
        return mcq(r, f"Which transport is the natural choice for {a}, and why?", "TCP, because every byte must arrive and in the right order", ["UDP, because it repeats lost packets", "UDP, because it keeps the bytes in order", "TCP, because it has no set-up delay", "TCP, because it has a smaller header than UDP"], "TCP gives reliable, ordered delivery, at the cost of set-up and possible waiting.")
    a = r.choice(udp)
    return mcq(r, f"Which transport is the natural choice for {a}, and why?", "UDP, because low delay matters more than perfect delivery by the transport", ["TCP, because late data is as useful as data on time", "UDP, because it guarantees delivery", "TCP, because it has no connection to set up", "UDP, because it controls congestion by itself"], "UDP has no set-up and never holds back new data while waiting for lost data.")


# ================================================================ 38 routing
def ipstr(x):
    return ".".join(str(x >> s & 255) for s in (24, 16, 8, 0))


def rand_ip(r):
    return r.choice([10 << 24 | r.randrange(2 ** 24), 172 << 24 | r.randrange(16, 32) << 16 | r.randrange(2 ** 16), 192 << 24 | 168 << 16 | r.randrange(2 ** 16)])


@gen(38, "Subnet addresses")
def subnet_addr(r):
    ip, n = rand_ip(r), r.randrange(17, 30)
    size = 2 ** (32 - n)
    net = ip // size * size
    what = r.choice(["network", "broadcast"])
    v = net if what == "network" else net + size - 1
    byte = 3 if n <= 24 else 4
    step = 2 ** ((8 * byte) - n)
    return Q(f"A host has the address {ipstr(ip)}/{n}. What is the {what} address of its subnet?", ansstr(ipstr(v)),
             [f"The prefix ends in byte {byte}, where blocks step by {step}.", f"The multiple of {step} at or below {ip >> (32 - 8*byte) & 255} is {net >> (32 - 8*byte) & 255}, so the network is {ipstr(net)}.", *([f"The next network starts {size} addresses later, and the broadcast address is one before that."] if what == "broadcast" else []), f"The {what} address is {ipstr(v)}."], marks=2)


@gen(38, "Hosts in a subnet")
def subnet_hosts(r):
    if r.random() < .5:
        n = r.randrange(18, 31)
        ip = rand_ip(r) >> (32 - n) << (32 - n)
        return Q(f"How many usable host addresses are there in the subnet {ipstr(ip)}/{n}? (Leave out the network and broadcast addresses.)", ansint(2 ** (32 - n) - 2), [f"Host bits: 32 - {n} = {32-n}.", f"$2^{{{32-n}}} - 2$ = {2**(32-n)-2}."], marks=2)
    h = r.choice([20, 25, 50, 60, 100, 120, 200, 300, 500, 900, 1500, 2000, 4000])
    b = 2
    while 2 ** b - 2 < h:
        b += 1
    return Q(f"A subnet must hold {h} hosts. What is the longest prefix length that has room for them? Give just the number after the slash.", ansint(32 - b), [f"{b-1} host bits give {2**(b-1)-2} hosts, which is too few.", f"{b} host bits give {2**b-2} hosts, which is enough.", f"Prefix length: 32 - {b} = {32-b}."], marks=2)


@gen(38, "Longest prefix match")
def lpm(r):
    a, b = r.choice([10, 172, 192, 203]), r.randrange(0, 200)
    c = r.randrange(0, 224) // 32 * 32
    rows = [(a << 24, 8), (a << 24 | b << 16, 16), (a << 24 | b << 16 | c << 8, r.choice([18, 19, 20]))]
    rows[2] = (rows[2][0] >> (32 - rows[2][1]) << (32 - rows[2][1]), rows[2][1])
    rows.append((a << 24 | b << 16 | (c + r.randrange(0, 8)) << 8, 24))
    rows.append((0, 0))
    ports = r.sample("ABCDEFG", 5)
    t = r.choice(rows)
    span = 2 ** (32 - t[1]) if t[1] else 2 ** 32
    ip = t[0] + r.randrange(1, span - 1)
    if ip >> 24 in (0, 127) or ip >> 24 > 223:
        return None
    hits = [i for i, (n, l) in enumerate(rows) if l == 0 or n >> (32 - l) == ip >> (32 - l)]
    best = max(hits, key=lambda i: rows[i][1])
    order = list(range(5))
    r.shuffle(order)
    tab = "; ".join(f"{ipstr(rows[i][0])}/{rows[i][1]} to {ports[i]}" for i in order)
    return Q(f"A forwarding table has these rows: {tab}. To which output is a packet for {ipstr(ip)} sent?", anstext(ports[best]),
             ["Matching rows: " + ", ".join(f"{ipstr(rows[i][0])}/{rows[i][1]}" for i in hits) + ".", f"The longest matching prefix is /{rows[best][1]}.", f"The packet goes to {ports[best]}."], marks=2)


@gen(38, "Fragmentation")
def frag(r):
    M = r.choice([576, 620, 800, 1000, 1200, 1400, 1500])
    L = r.randrange(2, 9) * 500 + r.choice([0, 20, 120, 300])
    if L <= M:
        return None
    data, per = L - 20, (M - 20) // 8 * 8
    n = math.ceil(data / per)
    q = f"An IPv4 packet of {L} bytes, including a 20-byte header, must cross a link with an MTU of {M} bytes. Every fragment also has a 20-byte header. "
    w = [f"Data: {L} - 20 = {data} bytes.", f"Largest data per fragment: {M} - 20 = {M-20}, rounded down to a multiple of 8, gives {per} bytes."]
    k = r.choice([0, 1, 2])
    if k == 0:
        return Q(q + "How many fragments are needed?", ansint(n), w + [f"{data} / {per} rounded up is {n}."], marks=3)
    if k == 1:
        v = data - (n - 1) * per
        return Q(q + "All fragments except the last are as large as possible. How many bytes of data are in the last fragment?", ansint(v), w + [f"{n} fragments are needed, and the first {n-1} carry {(n-1)*per} bytes.", f"The last carries {data} - {(n-1)*per} = {v} bytes."], marks=3)
    offs = [i * per // 8 for i in range(n)]
    return Q(q + "All fragments except the last are as large as possible. List the values of the fragment offset field, in units of 8 bytes.", ansseq(offs), w + [f"Each offset rises by {per} / 8 = {per//8}.", "Offsets: " + ", ".join(map(str, offs)) + "."], marks=3)


@gen(38, "Distance vector update")
def dv_update(r):
    k = r.choice([3, 4])
    nb = "ABCD"[:k]
    c = [r.randrange(1, 10) for _ in nb]
    d = [r.randrange(1, 15) for _ in nb]
    tot = [x + y for x, y in zip(c, d)]
    if tot.count(min(tot)) > 1:
        return None
    i = tot.index(min(tot))
    q = f"Router X has neighbours {', '.join(f'{n} (link cost {x})' for n, x in zip(nb, c))}. Their advertised distances to network Z are {', '.join(f'{n}: {x}' for n, x in zip(nb, d))}. "
    w = [f"Through {n}: {x} + {y} = {x+y}." for n, x, y in zip(nb, c, d)]
    if r.random() < .6:
        return Q(q + "What is X's new distance to Z?", ansint(tot[i]), w + [f"The smallest is {tot[i]}, through {nb[i]}."], marks=2)
    return Q(q + "Which neighbour does X choose as its next hop to Z?", anstext(nb[i]), w + [f"The smallest is {tot[i]}, so the next hop is {nb[i]}."], marks=2)


def rand_graph(r, n, p, lo=1, hi=12):
    V = "ABCDEFGH"[:n]
    E = {}
    for i in range(1, n):
        E[V[r.randrange(i)], V[i]] = r.randrange(lo, hi)
    for a, b in combinations(V, 2):
        if (a, b) not in E and r.random() < p:
            E[a, b] = r.randrange(lo, hi)
    return V, E


@gen(38, "Link state routing")
def ls_dijkstra(r):
    V, E = rand_graph(r, r.choice([5, 6]), .35)
    w = {**E, **{(b, a): c for (a, b), c in E.items()}}
    D, done, order = {V[0]: 0}, set(), []
    while len(done) < len(V):
        cand = sorted((D[v], v) for v in D if v not in done)
        if len(cand) > 1 and cand[0][0] == cand[1][0]:
            return None
        d, u = cand[0]
        done.add(u)
        order.append((u, d))
        for v in V:
            if (u, v) in w and v not in done:
                D[v] = min(D.get(v, 1e9), d + w[u, v])
    es = ", ".join(f"{a}-{b} {c}" for (a, b), c in sorted(E.items()))
    if r.random() < .5:
        return Q(f"A link state router A has this map (undirected links with costs): {es}. It runs Dijkstra's algorithm from itself. List all the routers in the order their distances become final, starting with A.", ansseq([u for u, _ in order]),
                 ["At each step take the router with the smallest tentative distance.", *[f"{u} is final at distance {d}." for u, d in order], "Order: " + ", ".join(u for u, _ in order) + "."], marks=3)
    t, d = order[-1]
    return Q(f"A link state router A has this map (undirected links with costs): {es}. What is the least cost from A to {t}?", ansint(d), ["Run Dijkstra's algorithm from A.", *[f"{u} is final at distance {x}." for u, x in order], f"The least cost to {t} is {d}."], marks=3)


@gen(38, "Protocol facts")
def routing_mcq(r):
    facts = {"BGP": ["advertises the list of autonomous systems on the path to each prefix", "chooses routes mainly by business policy", "rejects a route that contains its own AS number", "is used between separately run networks"],
             "OSPF": ["floods the state of each router's own links to every router in an area", "has every router run Dijkstra's algorithm on the same map"],
             "RIP": ["sends its table of distances only to its neighbours", "treats a distance of 16 as infinity", "can suffer from counting to infinity after a link fails"],
             "UDP": [], "NAT": ["rewrites private source addresses and ports"], "ARP": ["finds the link-layer address for an IPv4 address on the local network"]}
    p = r.choice([k for k in facts if facts[k]])
    f = r.choice(facts[p])
    lead = r.choice(["Which of these", "Which protocol or mechanism"])
    return mcq(r, f"{lead} {f}?", p, r.sample([k for k in facts if k != p], 5), f"{p} {f}.")


# ================================================================ 39 network flow
def ek(cap, s, t):
    """Edmonds-Karp with neighbours searched in alphabetical order. Returns value, list of (path, bottleneck), reachable set."""
    res = {}
    for (u, v), c in cap.items():
        res[u, v] = res.get((u, v), 0) + c
        res.setdefault((v, u), 0)
    V = sorted({x for e in cap for x in e})
    val, paths = 0, []
    while True:
        par, q = {s: None}, deque([s])
        while q:
            u = q.popleft()
            for v in V:
                if v not in par and res.get((u, v), 0) > 0:
                    par[v] = u
                    q.append(v)
        if t not in par:
            return val, paths, set(par)
        p, v = [t], t
        while par[v] is not None:
            v = par[v]
            p.append(v)
        p.reverse()
        b = min(res[e] for e in zip(p, p[1:]))
        for u, v in zip(p, p[1:]):
            res[u, v] -= b
            res[v, u] += b
        val += b
        paths.append(("".join(p), b))


def flow_net(r):
    mid = "abcd"[:r.choice([2, 3, 4])]
    cap = {}
    for m in mid:
        if m in mid[:2] or r.random() < .4:
            cap["s", m] = r.randrange(3, 15)
        if m in mid[-2:] or r.random() < .4:
            cap[m, "t"] = r.randrange(3, 15)
    for a, b in combinations(mid, 2):
        if r.random() < .7:
            cap[a, b] = r.randrange(2, 10)
    return cap


def net_txt(cap):
    return ", ".join(f"{u} to {v}: {c}" for (u, v), c in sorted(cap.items(), key=lambda e: (e[0][0] != "s", e[0])))


@gen(39, "Maximum flow", 2)
def mf_value(r):
    cap = flow_net(r)
    val, paths, S = ek(cap, "s", "t")
    if len(paths) < 2:
        return None
    cut = [f"{c}" for (u, v), c in cap.items() if u in S and v not in S]
    return Q(f"A flow network has these edges and capacities: {net_txt(cap)}. Find the value of the maximum flow from s to t.", ansint(val),
             [*[f"Augment along {', '.join(p)} by {b}." for p, b in paths], f"No more augmenting paths. The set reachable from s is {', '.join(sorted(S))}, a cut of capacity {' + '.join(cut)} = {val}.", f"The maximum flow is {val}."], marks=4)


@gen(39, "Minimum cuts")
def mf_mincut(r):
    cap = flow_net(r)
    val, paths, S = ek(cap, "s", "t")
    mids = sorted({x for e in cap for x in e} - {"s", "t"})
    caps = []
    for k in range(len(mids) + 1):
        for c in combinations(mids, k):
            T = {"s", *c}
            caps.append(sum(x for (u, v), x in cap.items() if u in T and v not in T))
    if caps.count(val) != 1 or len(paths) < 2:
        return None
    return Q(f"A flow network has these edges and capacities: {net_txt(cap)}. It has exactly one minimum cut (S, T). List the vertices in S, the side containing s, in alphabetical order.", ansseq(sorted(S)),
             [f"The maximum flow is {val}.", "In the final residual graph, find every vertex that can be reached from s.", f"S is {', '.join(sorted(S))}, with cut capacity {val}."], marks=3)


@gen(39, "Capacity of a cut")
def cut_cap(r):
    cap = flow_net(r)
    mids = sorted({x for e in cap for x in e} - {"s", "t"})
    if len(mids) < 3:
        cap[mids[1], mids[0]] = r.randrange(2, 10)
    S = {"s", *r.sample(mids, r.randrange(1, len(mids)))}
    if len(mids) >= 3:
        a = r.choice(mids[1:])
        cap.setdefault((a, mids[0]), r.randrange(2, 10))
    ac = [(e, c) for e, c in sorted(cap.items()) if e[0] in S and e[1] not in S]
    bk = [(e, c) for e, c in sorted(cap.items()) if e[1] in S and e[0] not in S]
    v = sum(c for _, c in ac)
    T = sorted({x for e in cap for x in e} - S)
    return Q(f"A flow network has these edges and capacities: {net_txt(cap)}. What is the capacity of the cut with S = {{{', '.join(sorted(S))}}} and T = {{{', '.join(T)}}}?", ansint(v),
             ["Edges from S to T: " + ", ".join(f"{a} to {b} ({c})" for (a, b), c in ac) + ".", ("Edges from T to S are not counted: " + ", ".join(f"{a} to {b}" for (a, b), _ in bk) + ".") if bk else "There are no edges from T to S to ignore.", f"Capacity: {' + '.join(str(c) for _, c in ac)} = {v}."], marks=2)


@gen(39, "Augmenting paths")
def aug_bottleneck(r):
    n = r.choice([3, 4])
    vs = ["s", *r.sample("abcde", n - 1), "t"]
    rows, resid = [], []
    back = r.randrange(1, n - 1) if n > 2 else None
    for i in range(n):
        c = r.randrange(6, 20)
        f = r.randrange(1, c)
        if i == back:
            rows.append(f"{vs[i+1]} to {vs[i]}: {f}/{c}")
            resid.append(f)
        else:
            rows.append(f"{vs[i]} to {vs[i+1]}: {f}/{c}")
            resid.append(c - f)
    b = min(resid)
    return Q(f"Some edges of a network are given as flow/capacity: {'; '.join(rows)}. By how much can the flow be increased along the residual path {', '.join(vs)}?", ansint(b),
             [f"The step from {vs[back]} to {vs[back+1]} uses a backward edge, whose residual capacity is the flow {resid[back]}.", "For forward edges the residual capacity is capacity minus flow.", "Residuals along the path: " + ", ".join(map(str, resid)) + ".", f"The bottleneck is the smallest: {b}."], marks=3)


@gen(39, "Edmonds-Karp trace")
def ek_paths(r):
    cap = flow_net(r)
    val, paths, S = ek(cap, "s", "t")
    if len(paths) < 3:
        return None
    return Q(f"Edmonds-Karp is run on this network, searching neighbours in alphabetical order: {net_txt(cap)}. List the amount added by each augmenting path, in order.", ansseq([b for _, b in paths]),
             [*[f"Path {', '.join(p)}: bottleneck {b}." for p, b in paths], "Amounts: " + ", ".join(str(b) for _, b in paths) + "."], marks=4)


@gen(39, "Bipartite matching")
def matching_size(r):
    n = r.choice([4, 5])
    jobs = ["1", "2", "3", "4", "5"][:n]
    can = {p: sorted(r.sample(jobs, r.choice([1, 1, 2, 2, 3]))) for p in NAMES[:n]}
    own = {}

    def tr(p, seen):
        for j in can[p]:
            if j not in seen:
                seen.add(j)
                if j not in own or tr(own[j], seen):
                    own[j] = p
                    return True
        return False
    m = sum(tr(p, set()) for p in can)
    if m == n and r.random() < .6:
        return None
    w = ["One largest matching: " + ", ".join(f"{p} with {j}" for j, p in sorted(own.items())) + "."]
    if m < n:
        for k in range(1, n + 1):
            bad = next((X for X in combinations(can, k) if len({j for p in X for j in can[p]}) == k - (n - m)), None)
            if bad:
                nb = sorted({j for p in bad for j in can[p]})
                w.append(f"{', '.join(bad)} can do only job{'s' if len(nb) > 1 else ''} {', '.join(nb)} between them, so at least {n-m} of the workers must be left out.")
                break
    else:
        w.append("Every worker is matched, so it cannot be larger.")
    return Q("Each worker can do these jobs: " + "; ".join(f"{p}: {', '.join(j)}" for p, j in can.items()) + ". Each worker takes at most one job and each job at most one worker. What is the size of the largest matching?", ansint(m), w + [f"The maximum matching has size {m}."], marks=3)


@gen(39, "Flow facts")
def flow_mcq(r):
    a, f = r.randrange(12, 60), 0
    k = r.choice([0, 1, 2])
    if k == 0:
        c = a + r.randrange(1, 15)
        return mcq(r, f"A network has a cut of capacity {c}, and someone has found a valid flow of value {a}. What can you conclude about the maximum flow?", f"It is between {a} and {c}", [f"It is exactly {a}", f"It is exactly {c}", f"It is more than {c}", f"It is less than {a}"], "Any flow is a lower bound on the maximum, and any cut is an upper bound.")
    if k == 1:
        return mcq(r, f"A flow of value {a} is found in a network that also has a cut of capacity {a}. What does this prove?", "The flow is maximum and the cut is minimum", ["The flow can still be improved", "The cut is a maximum cut", "Every edge in the network is full", "There is only one maximum flow"], "No flow is larger than any cut, so equal values mean that both are optimal.")
    V, E = r.choice([(10, 40), (20, 100), (50, 300), (100, 800)])
    return mcq(r, f"A network has {V} vertices, {E} edges and integer capacities up to {r.choice(['one million', 'ten million', 'one billion'])}. Which statement about finding a maximum flow is right?", "Edmonds-Karp has a time bound that does not depend on the capacities", ["Ford-Fulkerson with any paths always needs at most E augmentations", "Edmonds-Karp may never stop on integer capacities", "Ford-Fulkerson gives only an approximate answer", "Edmonds-Karp needs time proportional to the largest capacity"], "Edmonds-Karp takes O(VE²) time. With badly chosen paths Ford-Fulkerson can depend on the flow value.")


# ================================================================ 40 P and NP
def lit(l):
    return f"x_{l}" if l > 0 else f"\\lnot x_{-l}"


def cnf(F):
    return "$" + r" \land ".join("(" + r" \lor ".join(lit(l) for l in c) + ")" for c in F) + "$"


def rand_cnf(r, n, m, k):
    F = []
    while len(F) < m:
        c = tuple(v * r.choice([1, -1]) for v in sorted(r.sample(range(1, n + 1), k)))
        if c not in F:
            F.append(c)
    return F


def sat(F, a):
    return all(any((a[abs(l) - 1] == 1) == (l > 0) for l in c) for c in F)


@gen(40, "Checking a SAT certificate")
def sat_verify(r):
    n, m = 4, r.choice([4, 5, 6])
    F = rand_cnf(r, n, m, 3)
    a = [r.randrange(2) for _ in range(n)]
    ok = [any((a[abs(l) - 1] == 1) == (l > 0) for l in c) for c in F]
    if r.random() < .3 and all(ok):
        return None
    return Q(f"Take the formula {cnf(F)} and the assignment " + ", ".join(f"$x_{i+1} = {v}$" for i, v in enumerate(a)) + " (1 is true). How many of the clauses are satisfied?", ansint(sum(ok)),
             [f"Clause {i+1} is {'true' if o else 'false'}." for i, o in enumerate(ok)] + [f"{sum(ok)} of the {m} clauses are satisfied, so the certificate is {'accepted' if all(ok) else 'rejected'}."], marks=2)


@gen(40, "Counting satisfying assignments")
def sat_count(r):
    F = rand_cnf(r, 3, r.choice([2, 3, 4]), 2)
    good = [a for a in product([0, 1], repeat=3) if sat(F, a)]
    if not good:
        return None
    return Q(f"How many of the 8 assignments to $x_1, x_2, x_3$ satisfy {cnf(F)}?", ansint(len(good)), ["Go through the 8 rows of the truth table and keep those that make every clause true.", "Satisfying rows ($x_1x_2x_3$): " + ", ".join("".join(map(str, a)) for a in good) + ".", f"There are {len(good)}."], marks=3)


@gen(40, "3-SAT to independent set")
def red_is(r):
    F = rand_cnf(r, r.choice([3, 4, 5]), r.choice([3, 4]), 3)
    V = [(i, l) for i, c in enumerate(F) for l in c]
    opp = sum(1 for u, v in combinations(V, 2) if u[1] == -v[1])
    E = 3 * len(F) + opp
    return Q(f"The formula {cnf(F)} is reduced to independent set: one triangle for each clause, plus an edge between every pair of opposite literals. How many edges does the graph have?", ansint(E),
             [f"Triangles: 3 × {len(F)} = {3*len(F)} edges.", f"Pairs of opposite literals in different clauses: {opp}.", f"Total: {3*len(F)} + {opp} = {E} edges."], marks=3)


@gen(40, "Complementary problems")
def is_vc(r):
    n = r.randrange(10, 60)
    a = r.randrange(3, n - 2)
    k = r.choice([0, 1, 2])
    if k == 0:
        return Q(f"A graph has {n} vertices, and its largest independent set has {a} vertices. How many vertices are in its smallest vertex cover?", ansint(n - a), ["The complement of an independent set is a vertex cover.", f"{n} - {a} = {n-a}."], marks=2)
    if k == 1:
        return Q(f"A graph has {n} vertices, and its smallest vertex cover has {a} vertices. How many vertices are in its largest independent set?", ansint(n - a), ["The complement of a vertex cover is an independent set.", f"{n} - {a} = {n-a}."], marks=2)
    e = r.randrange(n, n * (n - 1) // 2)
    v = n * (n - 1) // 2 - e
    return Q(f"To reduce independent set to clique, a graph with {n} vertices and {e} edges is replaced by its complement (no self-loops). How many edges does the complement have?", ansint(v), [f"Number of pairs of vertices: {n} × {n-1} / 2 = {n*(n-1)//2}.", f"Subtract the edges present: {n*(n-1)//2} - {e} = {v}."], marks=2)


@gen(40, "Vertex cover approximation")
def vc_approx(r):
    n = r.choice([6, 7, 8])
    E = r.sample(list(combinations(range(1, n + 1), 2)), r.choice([6, 7, 8]))
    C, M = [], []
    for u, v in E:
        if u not in C and v not in C:
            C += [u, v]
            M.append((u, v))
    opt = next(k for k in range(1, n) if any(all(u in S or v in S for u, v in E) for S in combinations(range(1, n + 1), k)))
    es = ", ".join(f"({u},{v})" for u, v in E)
    if r.random() < .6:
        return Q(f"The 2-approximation for vertex cover takes edges in this order: {es}. Whenever neither end of an edge is in the cover, it adds both. List the vertices of the cover in increasing order.", ansseq(sorted(C)),
                 ["Edges that add both ends: " + ", ".join(f"({u},{v})" for u, v in M) + ".", "All the other edges are already covered when they are reached.", "Cover: " + ", ".join(map(str, sorted(C))) + "."], marks=3)
    return Q(f"A graph on vertices 1 to {n} has the edges {es}. How many vertices are in a smallest vertex cover?", ansint(opt), [f"A smallest cover is {next(S for S in combinations(range(1, n+1), opt) if all(u in S or v in S for u, v in E))}.", f"Checking every set of {opt-1} vertices shows that none covers all the edges.", f"The smallest cover has {opt} vertices."], marks=3)


@gen(40, "Cost of exhaustive search")
def brute_cost(r):
    n = r.choice([20, 24, 30, 32, 36, 40, 45, 50])
    lg = r.choice([6, 7, 8, 9])
    t = 2 ** n / 10 ** lg
    nm = {6: "one million", 7: "ten million", 8: "one hundred million", 9: "one billion (1000000000)"}[lg]
    what = r.choice([("a formula with {} variables", "assignments"), ("a set of {} items for subset sum", "subsets")])
    return Q(f"A program tests all {what[1]} for {what[0].format(n)}, checking {nm} per second. How many seconds does the full search take?", ansnum(t, unit="s"), [f"Candidates: $2^{{{n}}}$ = {2**n}.", f"Divide by the rate: {2**n} / {10**lg} = {fmt(t, 4)} s."], marks=2)


@gen(40, "Class membership")
def np_mcq(r):
    inp = ["Is there a path from s to t of length at most k in a graph with positive weights?", "Can this graph be coloured with 2 colours?", "Is this 2-CNF formula satisfiable?", "Does this bipartite graph have a matching of size k?", "Does this graph have an Euler circuit?", "Is there a spanning tree of total weight at most k?", "Is there a flow of value at least k in this network?"]
    npc = ["Can this graph be coloured with 3 colours?", "Is this 3-CNF formula satisfiable?", "Does this graph have a Hamiltonian cycle?", "Does this graph have a vertex cover of size k (k in the input)?", "Is there a simple path of length at least k?", "Is there a subset of these integers that adds up to exactly k?", "Does this graph have a clique of size k (k in the input)?"]
    easy = r.random() < .5
    a = r.choice(inp if easy else npc)
    opts = ["In P", "NP-complete", "Not in NP", "Undecidable"]
    right = opts[0] if easy else opts[1]
    return mcq(r, f"Assume that P is not equal to NP. How is this decision problem classified? \"{a}\"", right, [o for o in opts if o != right], "A polynomial-time algorithm is known for it." if easy else "A yes answer can be checked quickly, and known NP-complete problems reduce to it.")


@gen(40, "Direction of reductions")
def red_mcq(r):
    X = r.choice(["TIMETABLE", "PACKING", "ROUTING", "SEATING", "TILING", "SCHEDULE"])
    H = r.choice(["3-SAT", "CLIQUE", "VERTEX COVER", "SUBSET SUM", "3-COLOURING"])
    if r.random() < .5:
        return mcq(r, f"{H} is NP-complete. A student gives a polynomial-time reduction from {X} to {H}. What does this show?", f"{X} is no harder than {H}, up to polynomial factors", [f"{X} is NP-hard", f"{X} is in P", f"{H} is in P", f"{X} is undecidable"], f"To show that {X} is hard, the reduction must go from {H} to {X}.")
    return mcq(r, f"{H} is NP-complete and {X} is in NP. What would prove that {X} is NP-complete?", f"A polynomial-time reduction from {H} to {X}", [f"A polynomial-time reduction from {X} to {H}", f"An exponential-time algorithm for {X}", f"A polynomial-time verifier for {X}", f"An approximation algorithm for {X}"], f"An algorithm for {X} could then be used to solve {H}.")


# ================================================================ 41 automata
def rand_dfa(r, n):
    return {(q, c): r.randrange(n) for q in range(n) for c in "01"}


def dfa_txt(d, n):
    return "; ".join(f"from {q}: on 0 to {d[q,'0']}, on 1 to {d[q,'1']}" for q in range(n))


@gen(41, "Tracing a DFA")
def dfa_trace(r):
    n = r.choice([3, 4])
    d = rand_dfa(r, n)
    s = "".join(r.choice("01") for _ in range(r.choice([5, 6, 7])))
    st = [0]
    for c in s:
        st.append(d[st[-1], c])
    if len(set(st)) < 3:
        return None
    return Q(f"A DFA has start state 0 and these moves: {dfa_txt(d, n)}. List the states it visits on input {s}, including the start state.", ansseq(st),
             ["Start in state 0.", *[f"Read {c}: go to {q}." for c, q in zip(s, st[1:])], "States: " + ", ".join(map(str, st)) + "."], marks=3)


@gen(41, "Divisibility automaton")
def dfa_mod(r):
    k = r.choice([3, 5, 6, 7, 9, 11])
    v = r.randrange(20, 250)
    s = format(v, "b")
    st = [0]
    for c in s:
        st.append((2 * st[-1] + int(c)) % k)
    if r.random() < .6:
        return Q(f"A DFA reads a binary number, most significant bit first. Its state is the remainder modulo {k}, starting at 0, and on bit $b$ it moves from $r$ to $(2r + b) \\bmod {k}$. In which state does it finish on input {s}?", ansint(st[-1]),
                 ["States visited: " + ", ".join(map(str, st)) + ".", f"Check: {s} is {v} in decimal.", f"{v} mod {k} = {st[-1]}."], marks=2)
    return Q(f"A DFA reads a binary number, most significant bit first. Its state is the remainder modulo {k}, starting at 0. List the states it visits on input {s}, including the start state.", ansseq(st), [f"On bit b, state r goes to (2r + b) mod {k}.", "States: " + ", ".join(map(str, st)) + "."], marks=3)


def rand_nfa(r):
    N = {}
    for q in "ABC":
        for c in "01":
            N[q, c] = sorted(r.sample("ABC", r.choice([0, 1, 1, 2])))
    return N


def nfa_txt(N):
    return "; ".join(f"{q} on {c} to {' or '.join(N[q, c]) if N[q, c] else 'nowhere'}" for q in "ABC" for c in "01")


@gen(41, "NFA state sets")
def nfa_sets(r):
    N = rand_nfa(r)
    s = "".join(r.choice("01") for _ in range(r.choice([3, 4, 5])))
    S, tr = {"A"}, ["A"]
    for c in s:
        S = {t for q in S for t in N[q, c]}
        tr.append(", ".join(sorted(S)))
    if len(S) < 1 or len(set(tr)) < 3:
        return None
    return Q(f"An NFA has start state A and these moves: {nfa_txt(N)}. List, in alphabetical order, all the states it could be in after reading {s}.", ansseq(sorted(S)),
             ["Start with the set {A}.", *[f"After {s[:i+1]}: {{{tr[i+1]}}}." for i in range(len(s))], f"Possible states: {tr[-1]}."], marks=3)


@gen(41, "Subset construction")
def subset_count(r):
    N = rand_nfa(r)
    first = frozenset("A")
    seen, todo = [first], [first]
    while todo:
        S = todo.pop(0)
        for c in "01":
            T = frozenset(t for q in S for t in N[q, c])
            if T not in seen:
                seen.append(T)
                todo.append(T)
    if len(seen) < 3:
        return None
    show = [("{" + ", ".join(sorted(S)) + "}") if S else "the empty set" for S in seen]
    return Q(f"An NFA has start state A and these moves: {nfa_txt(N)}. The subset construction is applied, starting from {{A}}. How many states can be reached in the DFA? Count the empty set if it is reached.", ansint(len(seen)),
             ["From each set, collect the moves on 0 and on 1.", "Sets reached: " + "; ".join(show) + ".", f"That is {len(seen)} states."], marks=4)


@gen(41, "Counting strings")
def lang_count(r):
    n = r.choice([3, 4, 5, 6])
    L = [("contain at least one 1", lambda s: "1" in s), ("have an even number of 1s (zero is even)", lambda s: s.count("1") % 2 == 0), ("do not contain 11", lambda s: "11" not in s), ("end in 01", lambda s: s.endswith("01")),
         ("start and end with the same symbol", lambda s: s[0] == s[-1]), ("contain 00", lambda s: "00" in s), ("have exactly two 1s", lambda s: s.count("1") == 2), ("are palindromes", lambda s: s == s[::-1])]
    d, f = r.choice(L)
    ok = [s for s in map("".join, product("01", repeat=n)) if f(s)]
    ex = ", ".join(ok[:4]) + (" and so on" if len(ok) > 4 else "")
    return Q(f"How many binary strings of length {n} {d}?", ansint(len(ok)), [f"There are $2^{{{n}}}$ = {2**n} strings of length {n}.", f"Examples that fit: {ex}.", f"Counting them all gives {len(ok)}."], marks=2)


@gen(41, "Regular expressions")
def regex_match(r):
    import re
    pats = ["0*1", "(01)*", "1(0|1)*", "(0|1)*00", "0*10*", "(0|1)*11(0|1)*", "(00|1)*", "0(0|1)0*", "(1|01)*0*"]
    p = r.choice(pats)
    pool = ["".join(r.choice("01") for _ in range(r.choice([2, 3, 4, 5]))) for _ in range(30)]
    pool = list(dict.fromkeys(pool))
    y = [s for s in pool if re.fullmatch(p, s)]
    n = [s for s in pool if not re.fullmatch(p, s)]
    if not y or len(n) < 3:
        return None
    return mcq(r, f"Which string is matched in full by the regular expression `{p}`? (The bar means OR and * means zero or more copies.)", y[0], n[:4], f"`{y[0]}` can be built from the pattern `{p}`. The others cannot.")


@gen(41, "Classes of languages")
def lang_mcq(r):
    a, b = r.choice([("0", "1"), ("a", "b"), ("x", "y")])
    k = r.choice([3, 4, 5, 7])
    reg = [f"strings over {a} and {b} with a number of {a}s divisible by {k}", f"strings over {a} and {b} that end in {a}{b}{b}", f"strings over {a} and {b} with at most {k} {b}s", f"strings over {a} and {b} that contain {a}{a}{b}"]
    cfl = [f"strings of n copies of {a} followed by n copies of {b}", f"palindromes over {a} and {b}", f"strings with equal numbers of {a}s and {b}s"]
    dec = [f"strings of the form ww, where w is any string over {a} and {b}", f"strings of n copies of {a}, then n of {b}, then n of c", f"strings of {a}s whose length is a prime number"]
    i = r.randrange(3)
    ans = ["Regular", "Context-free but not regular", "Decidable but not context-free"]
    return mcq(r, f"Where does this language belong: {r.choice([reg, cfl, dec][i])}?", ans[i], [x for x in ans if x != ans[i]] + ["Not decidable"], ["A finite number of states can remember all that is needed.", "One stack is enough, but a finite number of states is not.", "One stack is not enough, but a program can easily check membership."][i])


@gen(41, "Decidability")
def decid_mcq(r):
    und = ["whether a program halts on every input", "whether two programs compute the same function", "whether a program ever prints the word done", "whether a program's language is empty", "whether a program ever reaches a given line"]
    dec = ["whether a program halts within {} steps on a given input", "whether a DFA with {} states accepts any string", "whether a program's source has more than {} lines", "whether a context-free grammar with {} rules generates a given string", "whether two DFAs with {} states each accept the same language"]
    n = r.choice([50, 100, 500, 1000])
    d = r.random() < .5
    a = r.choice(dec).format(n) if d else r.choice(und)
    A = "Decidable, because a calculation that always finishes can settle it"
    B = "Undecidable, because it is a non-trivial question about what programs do"
    return mcq(r, f"Is there an algorithm that always decides correctly {a}?", A if d else B, [B if d else A, "Undecidable, but only because computers are too slow", "Decidable, because every yes or no question about code can be decided"], "It needs only a bounded amount of checking." if d else "The halting problem reduces to it, so no algorithm can answer it for every program.")
