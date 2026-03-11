#!/usr/bin/env python3
"""sandwich - Insert text between header/footer. Zero deps."""
import sys
def main():
    header=sys.argv[sys.argv.index('-h')+1] if '-h' in sys.argv else ''
    footer=sys.argv[sys.argv.index('-f')+1] if '-f' in sys.argv else ''
    if header:print(header)
    for line in sys.stdin:print(line,end='')
    if footer:print(footer)
if __name__=='__main__':main()
