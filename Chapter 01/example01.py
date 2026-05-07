import argparse
import urllib.request

def check_url(url, timeout):
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            return response.status
    except Exception as e:
        return str(e)

def main():
    parser = argparse.ArgumentParser(
        description="Check the health of a list of URLs"
    )
    parser.add_argument("urls", nargs="+", help="URLs to check")
    parser.add_argument(
        "--timeout",
        type=int,
        default=5,
        help="Request timeout in seconds (default: 5)"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Show detailed output"
    )
    args = parser.parse_args()

    for url in args.urls:
        status = check_url(url, args.timeout)
        if args.verbose:
            print(f"Checking {url}...")
        print(f"{url}: {status}")

if __name__ == "__main__":
    main()