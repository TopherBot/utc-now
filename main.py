#!/usr/bin/env python3
'''utc-now: print current UTC time in ISO‑8601 format.'''
import datetime

def main():
    # Get current UTC time
    now = datetime.datetime.utcnow()
    # Format as ISO‑8601 with trailing 'Z'
    iso = now.replace(microsecond=0).isoformat() + 'Z'
    print(iso)

if __name__ == '__main__':
    main()
