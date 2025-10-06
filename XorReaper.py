import string
from pwn import *

# DETERMINIG colours
RED = "\033[91m"
GREEN = "\033[92m"
RESET = "\033[0m"

#IGNORE  ASCII
banner = RED + r"""
 /$$   /$$  /$$$$$$  /$$$$$$$                       /$$$$$$                               
| $$  / $$ /$$__  $$| $$__  $$                     /$$__  $$                              
|  $$/ $$/| $$  \ $$| $$  \ $$  /$$$$$$   /$$$$$$ | $$  \ $$  /$$$$$$   /$$$$$$   /$$$$$$ 
 \  $$$$/ | $$  | $$| $$$$$$$/ /$$__  $$ /$$__  $$| $$$$$$$$ /$$__  $$ /$$__  $$ /$$__  $$
  >$$  $$ | $$  | $$| $$__  $$| $$  \__/| $$$$$$$$| $$__  $$| $$  \ $$| $$$$$$$$| $$  \__/
 /$$/\  $$| $$  | $$| $$  \ $$| $$      | $$_____/| $$  | $$| $$  | $$| $$_____/| $$      
| $$  \ $$|  $$$$$$/| $$  | $$| $$      |  $$$$$$$| $$  | $$| $$$$$$$/|  $$$$$$$| $$      
|__/  |__/ \______/ |__/  |__/|__/       \_______/|__/  |__/| $$____/  \_______/|__/      
                                                            | $$                          
                                                            | $$                          
                                                            |__/                          
""" + RESET

print(banner)
print(GREEN + "created by farhaz\n" + RESET)

aexim = input("ENTER YOUR XOR HASH (hex): ").strip()

charset = string.ascii_letters + string.digits


enc_flag = bytes.fromhex(aexim)

# flags prefix and  defiining its inners
part_flag = b'THM{'

part_key = xor(enc_flag, part_flag)[:4]

# Brute force 
for c in charset:
    key = part_key + c.encode()
    dec_flag = xor(enc_flag, key).decode(errors="ignore")
    if dec_flag.endswith("}"):
        print("[+] Possible flag:", dec_flag)
