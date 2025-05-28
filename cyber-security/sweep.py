import subprocess
import datetime
import re
import argparse
import os

def write_result(filename, ping):
    with open(filename, "w") as f:
        f.write(f"start time {datetime.datetime.now()}\n\n")
        for result in ping:
            f.write(result)
        f.write(f"\nend time {datetime.datetime.now()}")

def ping_subnet(subnet):
    for addr in range(1, 255):
        try:
            yield subprocess.check_output(["ping", f"{subnet}.{addr}", "-n", "1"]).decode()
        except subprocess.CalledProcessError as e:
            yield f"Error pinging {subnet}.{addr}: {e}\n"

def main(subnet, filename):
    write_result(filename, ping_subnet(subnet))

def parse_argument():
    parser = argparse.ArgumentParser(usage='%(prog)s [option] <subnet>',
                                    description='ip checker',
                                    epilog="python ipscanner.py 192.168.1 -f somefile.txt")
    parser.add_argument('subnet', type=str, help='the subnet you want to ping')
    parser.add_argument('-f', '--filename', type=str, help='the filename')
    args = parser.parse_args()

    if not re.match(r"(\d{1,3}\.\d{1,3}\.\d{1,3})", args.subnet) \
        or any(a not in range(1, 255) for a in map(int, args.subnet.split("."))):
        parser.error("this is not a valid subnet")

    if " " in args.filename:
        parser.error("there cannot be whitespace in the namefile")

    if not args.filename.endswith(".txt"):
        parser.error("filename must end with .txt")

    if os.path.exists(args.filename):
        parser.error("file already exists")

    return args.subnet, args.filename

if __name__ == "__main__":
    main(*parse_argument())