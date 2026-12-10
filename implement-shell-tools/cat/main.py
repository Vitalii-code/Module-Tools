import argparse
import pathlib
import sys


TAB = "\t"
NEWLINE = "\n"
PADDING_AMOUNT = 6
SPACE = " "


def numbered_print(lines, args):
    line_index = 1
    for line in lines:
        output = ""

        if args.number or args.number_nonblank and line != NEWLINE:
            output += str(line_index) + " "
            line_index += 1

        output += line

        print(output, end="")


def main():
    parser = argparse.ArgumentParser(
        prog="cat",
        description="Prints the contents of a file",
    )

    # add arguments
    parser.add_argument("file_paths", nargs="+", type=pathlib.Path)
    parser.add_argument(
        "-n", "--number", action="store_true", help="number all output lines"
    )
    parser.add_argument(
        "-b",
        "--number-nonblank",
        action="store_true",
        help="number nonempty output lines, overrides -n",
    )

    args = parser.parse_args()

    # override -n when -b is set
    if args.number_nonblank:
        args.number = False

    for path in args.file_paths:
        try:
            with open(path) as file:
                if args.number or args.number_nonblank:
                    numbered_print(file.readlines(), args)
                else:
                    print(file.read(), end="")

        except OSError as e:
            print(f"{parser.prog}: {path}: {e.strerror}", file=sys.stderr)


if __name__ == "__main__":
    main()
