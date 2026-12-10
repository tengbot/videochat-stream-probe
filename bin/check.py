#!/usr/bin/env python3
import sys, urllib.request
u = sys.argv[1] if len(sys.argv) > 1 else 'https://videochat.im/'
print(u, urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=10).status)
