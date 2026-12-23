Step	Command	Question
1	ip -br link	Is the interface up?
2	ip -br addr	Does it have an IP address?
3	ip route	Is the routing table correct?
4	ping -c 4 GATEWAY_IP	Can I reach the gateway?
5	ping -c 4 1.1.1.1	Can I reach an external IP?
6	resolvectl query example.com	Does DNS work?
7	ss -tulpn	Is the service listening?
8	nc -vz HOST PORT	Is the TCP port reachable?
9	curl -I --max-time 10 https://example.com	Does the application respond?
