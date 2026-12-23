---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 15
page: "source"
tags: ["oc/ch15", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> **Source** [[15 Simple Notes|Simple]] [[15 Derivations|Proofs]] [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Source Notes|◀ 14]] [[16 Source Notes|16 ▶]]

# 15 · Networks and the internet

> [!lede]
> The full notes for chapter 15, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 15 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside *An Introduction to Computer Networks* (Dordal) and Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 15, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 15})
```

## Contents
[[#15.1 Sending data|15.1]] · [[#15.2 Packet switching and routing|15.2]] · [[#15.3 The TCP/IP stack|15.3]] · [[#15.4 IP addresses and subnet masks|15.4]] · [[#15.5 Names, DNS, DHCP and NAT|15.5]] · [[#15.6 Topologies, network models and wireless|15.6]] · [[#15.7 Security and the web|15.7]]

## 15.1 Sending data

> [!sec]- Read 15.1
> A **protocol** is a set of rules for communication between devices. Without agreed rules on format, speed and error handling, the receiver could not make sense of the bits.
>
> **Serial transmission** sends one bit at a time along a single line. **Parallel transmission** sends several bits at the same moment along separate lines. Parallel links are limited to short distances because of skew (bits sent together arrive at slightly different times) and crosstalk (signals on neighbouring wires interfere). Long links are therefore serial.
>
> In **asynchronous transmission** the clocks of the sender and receiver are not kept in step. Each character is framed by a start bit and a stop bit, and the start bit tells the receiver when to begin sampling. In synchronous transmission a shared timing signal keeps the two in step.
>
> | Term | Meaning |
> |---|---|
> | Bit rate | bits sent per second |
> | Baud rate | signal changes per second |
> | Bandwidth | the range of frequencies a medium can carry, which limits the bit rate |
> | Latency | the delay between an action starting and its effect |
>
> If each signal change can take one of $L$ levels, it carries $\log_2 L$ bits, so bit rate = baud rate × bits per signal. With 4 levels the bit rate is twice the baud rate.
>
> > [!example] Time to send a file
> > A 6 MB file is sent at 48 Mbit/s with a latency of 20 ms (1 MB = 1,000,000 bytes).
> > Bits to send: $6 \times 10^6 \times 8 = 48 \times 10^6$.
> > Sending time: $48 \times 10^6 \div (48 \times 10^6) = 1$ s.
> > Total: 1 s + 0.02 s = 1.02 s.


## 15.2 Packet switching and routing

> [!sec]- Read 15.2
> In **packet switching** a message is split into packets that travel separately across the network and are put back together at the other end. Each packet has a header and a payload, and may have a trailer.
>
> | Part | Typical contents |
> |---|---|
> | Header | source and destination addresses, sequence number, time to live |
> | Payload | a piece of the data |
> | Trailer | an error check such as a checksum or CRC |
>
> A **router** connects networks and forwards each packet towards its destination, using a routing table to choose the next hop. Packets of one message may take different routes and arrive out of order, so the receiver uses sequence numbers to reorder them. The **time to live** is a number reduced by one at every router, and a packet that reaches zero is thrown away. This stops lost packets going round for ever.
>
> **Circuit switching** sets up one dedicated path for the whole communication, as old telephone networks did.
>
> | | Packet switching | Circuit switching |
> |---|---|---|
> | Path | may differ for each packet | one fixed path |
> | Link use | shared, so efficient | reserved, even when silent |
> | If a link fails | packets are sent another way | the connection is lost |
> | Delay | varies, packets may need reordering | steady once set up |
>
> A **gateway** joins two networks that use different protocols, by removing the old header and trailer from each packet and adding new ones.


## 15.3 The TCP/IP stack

> [!sec]- Read 15.3
> The **TCP/IP stack** divides the work of networking into four layers, each using the one below it. Because each layer has a fixed interface, one can be changed (say, wired to wireless) without rewriting the others.
>
> | Layer | Job | Examples |
> |---|---|---|
> | Application | provides network services to programs | HTTP, HTTPS, FTP, SMTP, POP3, IMAP, SSH, DNS |
> | Transport | connects the two end programs, splits data into numbered segments, resends lost ones | TCP, UDP |
> | Network (internet) | adds IP addresses and routes packets | IP |
> | Link | sends frames over one physical link using MAC addresses | Ethernet, Wi-Fi |
>
> **Encapsulation** means that each layer wraps the data from the layer above with its own header. The receiver removes the headers in the opposite order.
>
> ```python
> data = "GET /index.html"
> segment = f"[TCP 50231->80]{data}"
> packet = f"[IP 10.0.0.5->93.184.216.34]{segment}"
> frame = f"[MAC]{packet}[CRC]"
> print(frame)
> # [MAC][IP 10.0.0.5->93.184.216.34][TCP 50231->80]GET /index.html[CRC]
> ```
>
> A **port number** identifies which program on a device the data is for. Servers use well-known ports: HTTP 80, HTTPS 443, FTP 21 (control) and 20 (data), SSH 22, SMTP 25, POP3 110. The client normally uses a temporary port chosen by its operating system. An IP address together with a port is called a **socket address**, for example `93.184.216.34:80`.
>
> A **MAC address** is a 48-bit identifier given to a network interface, normally by its manufacturer, and written as 12 hex digits. The MAC addresses in a frame change at each hop, while the source and destination IP addresses normally stay the same (NAT is an exception).
>
> **TCP** sets up a connection, acknowledges data and resends what is lost. **UDP** just sends, which suits live video or games where a late packet is useless.


## 15.4 IP addresses and subnet masks

> [!sec]- Read 15.4
> An **IPv4 address** has 32 bits, written as four decimal numbers from 0 to 255. IPv6 uses 128 bits, written as eight groups of four hex digits, because the 4.3 billion IPv4 addresses were not enough.
>
> An address has a network part followed by a host part. The **subnet mask** has 1s in the network positions and 0s in the host positions. A bitwise AND of the address and the mask gives the **network identifier**, the part shared by every device on that subnet. A device compares network identifiers to decide whether to deliver directly or send to its router (the default gateway).
>
> > [!example] Are 192.168.5.70 and 192.168.5.130 on the same subnet?
> > The mask is 255.255.255.192. Its last byte is 11000000.
> > 70 is 01000110. AND with 11000000 gives 01000000 = 64.
> > 130 is 10000010. AND with 11000000 gives 10000000 = 128.
> > The network identifiers are 192.168.5.64 and 192.168.5.128. They differ, so the devices are on different subnets.
>
> ```python
> def network(ip, mask):
>     pairs = zip(ip.split("."), mask.split("."))
>     return ".".join(str(int(a) & int(b)) for a, b in pairs)
>
> print(network("192.168.5.70", "255.255.255.192"))    # 192.168.5.64
> print(network("192.168.5.130", "255.255.255.192"))   # 192.168.5.128
> ```
>
> With $h$ host bits there are $2^h$ addresses, but two are reserved: all 0s is the network itself and all 1s is the broadcast address. So there are $2^h - 2$ usable host addresses. The prefix form `/26` means that the first 26 bits are the network part.


## 15.5 Names, DNS, DHCP and NAT

> [!sec]- Read 15.5
> A **URL** gives the full address of a resource. In `https://www.example.co.uk/shop/index.html` the parts are the protocol (`https`), the fully qualified domain name (`www.example.co.uk`, where `www` is the host) and the path to the file.
>
> The **Domain Name System** translates domain names into IP addresses. Names form a hierarchy: `.uk`, then `co.uk`, then `example.co.uk`. No single machine stores all of them. A lookup usually works like this:
>
> 1. The computer checks its own cache, then asks its DNS resolver.
> 2. If the resolver does not have the answer cached, it asks a root server, which points to the server for the top-level domain.
> 3. That server points to the authoritative server for the domain.
> 4. The authoritative server returns the IP address, which is cached for next time.
>
> **Internet registries** are organisations that allocate blocks of IP addresses. There are five regional ones. Registrars sell domain names.
>
> **DHCP** gives a device an IP address automatically when it joins a network, along with the subnet mask, default gateway and DNS server. An address is leased, so it can be reused after the device leaves.
>
> **Private addresses** (10.0.0.0/8, 172.16.0.0/12 and 192.168.0.0/16) can be used in any local network but are not routed on the public internet. **Network address translation** lets many private devices share one public address: the router swaps the private address and port for its own, and keeps a table so that replies can be sent back to the right device. **Port forwarding** is a fixed entry in the router that sends traffic arriving at a chosen port to a chosen internal device, so a server inside the network can be reached from outside.


## 15.6 Topologies, network models and wireless

> [!sec]- Read 15.6
> The **physical topology** is how the cables are laid out. The **logical topology** is how the data actually flows. In a **star network** every device has its own link to a central switch. In a **bus network** all devices share one main cable with a terminator at each end. A network that is wired as a star can act as a logical bus if the centre is a hub that repeats everything to everyone.
>
> | | Star | Bus |
> |---|---|---|
> | Cable fault | affects one device | can stop the whole network |
> | Collisions | avoided with a switch | common when busy |
> | Cost | more cable and a switch | less cable |
> | Weak point | the central switch | the main cable |
>
> In the **client-server model** clients send requests and a central server provides services such as files, logins and backups. In a **peer-to-peer network** every device has equal status, sharing resources directly with others. Client-server suits a school or a company, because security and backups are managed centrally, but it costs more and depends on the server. Peer-to-peer suits a small office or file sharing, but security depends on every machine.
>
> **Wireless networks** need an access point and a wireless adapter in each device. A Wi-Fi station cannot reliably detect a collision while it is sending, so it tries to avoid one with **CSMA/CA** (carrier sense multiple access with collision avoidance):
>
> 1. Listen to the channel. If it is busy, wait until it is free, then wait a random back-off time.
> 2. If RTS/CTS is used, send a Request to Send and wait for a Clear to Send from the access point.
> 3. Send the data, then wait for an acknowledgement. If none arrives, back off and try again.
>
> RTS/CTS helps with the **hidden node problem**, where two stations can both reach the access point but cannot hear each other. A wireless network is protected with WPA2 or WPA3 encryption. A MAC address allow list and hiding the **SSID** (the network name) add only a little protection, since MAC addresses can be copied and hidden names can be discovered.


## 15.7 Security and the web

> [!sec]- Read 15.7
> A **firewall** controls the traffic between two networks. **Packet filtering** checks the addresses, ports and protocol in each packet header against rules. **Stateful inspection** also keeps track of current connections, so it can reject packets that do not belong to one. A **proxy server** makes requests on behalf of clients, which hides their addresses and allows caching, logging and blocking of sites.
>
> | Threat | What it does |
> |---|---|
> | Virus | attaches to a file and spreads when that file is run |
> | Worm | copies itself across networks without needing a host file |
> | Trojan | pretends to be useful software |
>
> Defences include applying updates quickly, checking all input, good code quality, anti-malware software and training users.
>
> A website has client-side and server-side processing. **Client-side processing** runs in the browser (for example JavaScript): it responds quickly and reduces load on the server. **Server-side processing** runs on the web server: it can use the database and cannot be altered by the user. A form may be checked on the client for speed, but it must be checked again on the server, because client code can be bypassed.
>
> Search engines use crawlers to build an index of pages. **PageRank** scores a page by the number and the quality of the pages that link to it. With damping factor $d$ (often 0.85), a page A linked from pages $T_i$, each with $C(T_i)$ outgoing links, has $PR(A) = (1 - d) + d \sum PR(T_i)/C(T_i)$.
>
> **Where the boards differ:** OCR includes circuit switching, HTML, CSS and JavaScript, and PageRank. AQA includes CSMA/CA, subnet masks, DHCP, NAT and port forwarding, sockets, thin and thick clients, and the JSON and XML formats used by web services.

## Key Terms

[[15 Definitions#Protocol|protocol]], [[15 Definitions#Packet switching|packet switching]], [[15 Definitions#Circuit switching|circuit switching]], [[15 Definitions#Router|router]], [[15 Definitions#Gateway|gateway]], [[15 Definitions#MAC address|mac address]], [[15 Definitions#Port number|port number]], [[15 Definitions#Subnet mask|subnet mask]], [[15 Definitions#Domain Name System|domain name system]], [[15 Definitions#DHCP|DHCP]], [[15 Definitions#Network address translation|network address translation]], [[15 Definitions#Firewall|firewall]], [[15 Definitions#Client-server model|client-server model]], [[15 Definitions#CSMA/CA|CSMA/CA]]

## Summary

How data is split into packets, addressed, routed and protected as it crosses networks.

---
Worked problems are in [[15 Practice Questions]] and the chapter paper is [[15 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 15})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 15, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
