import hashlib
import sys


def generate_hash(hash_type, password):
    password = password.encode()

    if hash_type == "md5":
        return hashlib.md5(password).hexdigest()

    elif hash_type == "sha1":
        return hashlib.sha1(password).hexdigest()

    elif hash_type == "sha256":
        return hashlib.sha256(password).hexdigest()

    else:
        return None


def crack_hash(hash_type, target_hash, wordlist):
    try:
        with open(wordlist, "r", encoding="utf-8", errors="ignore") as file:

            for line in file:
                password = line.strip()

                hashed_password = generate_hash(hash_type, password)

                print(f"Trying: {password}")

                if hashed_password == target_hash:
                    print("\n[+] Password Found:", password)
                    return

        print("\n[-] Password Not Found In Wordlist")

    except FileNotFoundError:
        print("[-] Wordlist file not found")


def main():

    if len(sys.argv) != 4:
        print("Usage:")
        print("python hash_cracker.py <hash_type> <target_hash> <wordlist>")
        print("Example:")
        print("python hash_cracker.py md5 5f4dcc3b5aa765d61d8327deb882cf99 wordlist.txt")
        return

    hash_type = sys.argv[1].lower()
    target_hash = sys.argv[2]
    wordlist = sys.argv[3]

    if hash_type not in ["md5", "sha1", "sha256"]:
        print("[-] Supported hash types: md5, sha1, sha256")
        return

    crack_hash(hash_type, target_hash, wordlist)


if __name__ == "__main__":
    main()

