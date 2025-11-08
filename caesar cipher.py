"""
caesar_cipher.py
Robust caesar cipher with cli and functions for encryption and decryption
support lowercase,uppercase,and preserves special charecters
handles both positive and negative shifts
"""
from ast import arg
from typing import Callable

def normalize_shift(shift:int)-> int:
    """ Reduce the shift range 0-25."""
    return shift%26

def shift_char(c:str,shift: int)->str:
    """shift single alphabet by shift"""
    if 'A'<=c<='Z':
        start=ord('A')
        return chr((ord(c)-start+shift)%26+start)
    if'a'<=c<='z':
        start=ord('a')
        return chr((ord(c) -start +shift)%26 +start)
    return c #non-alpha charecter
def caeser_transform(text:str,shift:int,mode:str="encrypt")->str:
    #trnsforming either encrypt or decrypt
    if not isinstance(shift,int):
        raise TypeError("shift must be an integer")
    shift=normalize_shift(shift)
    if mode == "decrypt":
        shift=-shift
    return ''.join(shift_char(c,shift) for c in text)
    if mode not in("encrypt" or "decrypt"):
        raise ValueError("mode must be in encypt or decrypt")
   
    

def encrypt(text:str,shift:int)->str:
    return caeser_transform(text,shift,mode="encrypt")

def decrypt(text:str,shift:int)->str:
    return caeser_transform(text,shift,mode="decrypt")

if __name__=="__main__":
    import sys
    import argparse
    # cli()
    text=input("enter a message:")
    shift=int(input("enter a shift value"))
    mode=input("enter a mode").lower().strip()
    result=caeser_transform(text,shift,mode)
    print("result:",result)
