#!/usr/bin/env python3
"""uuidparse - Parse and inspect UUIDs. Zero deps."""
import sys,uuid
def main():
    for arg in sys.argv[1:]:
        try:
            u=uuid.UUID(arg)
            print(f'UUID:    {u}')
            print(f'Version: {u.version}')
            print(f'Variant: {u.variant}')
            print(f'Hex:     {u.hex}')
            print(f'Int:     {u.int}')
            print(f'URN:     {u.urn}')
            if u.version==1:
                import datetime
                ts=(u.time-0x01b21dd213814000)/1e7
                print(f'Time:    {datetime.datetime.fromtimestamp(ts)}')
                print(f'Node:    {u.node:012x}')
        except Exception as e:print(f'Invalid: {e}')
        print()
if __name__=='__main__':main()
