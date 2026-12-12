import os
import pathlib
import sys
import argparse

TAB = "\t"
NEWLINE = "\n"
PADDING_AMOUNT = 6
SPACE = " "


def numbered_print(lines, args, line_index):
    for line in lines:
        output = ""

        if args.number or args.number_nonblank and line != NEWLINE:
            # original cat uses 6 spaces as padding + TAB
            output += str(line_index).rjust(PADDING_AMOUNT, " ") + TAB
            line_index += 1

        output += line

        print(output, end="")

    return line_index


def main():
    parser = argparse.ArgumentParser(
        prog="ls",
        description="Prints the contents of a file",
    )

    # add arguments
    parser.add_argument(
        "file_paths",
        nargs="*",
        type=pathlib.Path,
        default=[pathlib.Path(".")],
    )
    parser.add_argument("-a", "--all", action="store_true", help="show hidden files")
    parser.add_argument(
        "-1",
        action="store_true",
        help="only use one column when printing folder contents",
    )

    args = parser.parse_args()

    for path in args.file_paths:
        try:
            dir = os.listdir(path)
            print(dir)
            # with open(path) as file:
            #     pass

        except OSError as e:
            print(f"{parser.prog}: {path}: {e.strerror}", file=sys.stderr)


if __name__ == "__main__":
    main()
