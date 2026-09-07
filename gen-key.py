#!/usr/bin/env python

import random, string, os

key = "".join([random.choice(string.printable) for _ in os.urandom(24)])
#print(key)
print(f"SECRET_KEY=\"${key}\"")
