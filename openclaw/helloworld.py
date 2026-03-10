#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HelloWorld with Lobster Art
A fun Python program that prints a lobster ASCII art.
"""

def print_lobster():
    """Print a beautiful lobster ASCII art."""
    lobster = r'''
           ___
         .'   `'.
        /   _    \
       |  (8)  (8) |
       |    __    |
        \  (__)  /
         `".__."'
           |  |
      __   |  |   __
     /  \  |  |  /  \
    |    \_|__|_/    |
    |                  |
    |   __        __  |
     \  \ \      / /  /
      \  \ \    / /  /
       \  \ \  / /  /
        \  \ \/ /  /
         \  \  /  /
          \  ||  /
           | || |
           | || |
          /| || |\
         / | || | \
        /  | || |  \
       /___| || |___\
           | || |
           |_||_|
           /_\/_\
          (______)
    '''
    print(lobster)
    print("\n    🦞 Hello, Claw! Welcome to OpenClaw! 🦞\n")


def main():
    """Main entry point."""
    print("=" * 50)
    print("       LOBSTER HELLO WORLD")
    print("=" * 50)
    print_lobster()


if __name__ == "__main__":
    main()
