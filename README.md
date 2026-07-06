# Python Basic Hash Cracker

A beginner-friendly password auditing tool built in Python.
This project performs dictionary attacks against hashed passwords using a wordlist.

## Features

* MD5 support
* SHA1 support
* SHA256 support
* Dictionary attack
* Command-line interface
* Fast hash comparison
* Beginner-friendly code

## Supported Hash Types

* MD5
* SHA1
* SHA256

## Requirements

Install Python 3.

No external libraries are required.

## Usage

```bash
python hash_cracker.py <hash_type> <target_hash> <wordlist>
```

## Example

```bash
python hash_cracker.py md5 5f4dcc3b5aa765d61d8327deb882cf99 wordlist.txt
```

## Example Wordlist

```text
123456
password
admin
hello
qwerty
```

## Example Output

```text
Trying: 123456
Trying: password

[+] Password Found: password
```

## Project Structure

```text
Python-Basic-Hash-Cracker/
│
├── hash_cracker.py
├── wordlist.txt
├── README.md
```

## Skills Learned

* Python file handling
* Hashing with hashlib
* Dictionary attack concepts
* Command-line arguments
* Password auditing basics

## Educational Purpose

This project is intended for:

* cybersecurity learning
* ethical password auditing
* CTF practice
* security education

Use only in authorized environments.

## Future Improvements

* Multi-threading
* Auto hash detection
* Colored terminal output
* Save cracked passwords
* Progress counter
* Rule-based mutations
* Session restore
* Additional hash support
