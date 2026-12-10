import argparse
import pathlib
import sys


TAB = "\t"
NEWLINE = "\n"
PADDING_AMOUNT = 6
SPACE = " "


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
                    print("Print the file line by line")
                else:
                    print(file.read(), end="")

        except OSError as e:
            print(f"{parser.prog}: {path}: {e.strerror}", file=sys.stderr)


if __name__ == "__main__":
    main()
