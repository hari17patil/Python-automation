import sys

def _count_line(filename):
    with open(filename) as f:
        return len(f.readlines())

if __name__ == '__main__':
        if len(sys.argv) < 2:
            print("Usage: python count_line.py <filename>")
            sys.exit(1)

filename = sys.argv[1]
number_line = _count_line(filename)
print(f"number of line: {number_line} and file is {filename}")



