#!/usr/bin/env python
import argparse
import Triangle

def main ():
    parser = argparse.ArgumentParser(description="A CLI tool to visualise Pascal's Triangle")
    parser.add_argument("rows", type=int,help="Number of rows in Pascal's Triangle")
    args = parser.parse_args()

    Triangle.initialise_rows(args.rows)

if __name__ == "__main__":
    main()