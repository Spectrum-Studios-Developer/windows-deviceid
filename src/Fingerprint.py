import subprocess
import sys
import platform
import hashlib

def get_uuid():
    if sys.platform != "win32":
        raise OSError("UUID retrieval only supported on Windows")
    return subprocess.check_output(
        ["powershell", "-Command", "(Get-CimInstance Win32_ComputerSystemProduct).UUID"]
    ).decode().strip().replace("-", "")

def to_hex(s):
    return s.encode("utf-8").hex().upper()

def _sha256(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

class Fingerprint:
    @staticmethod
    def generate() -> str:
        parts = [
            to_hex(get_uuid()),
            to_hex(sys.platform),
            to_hex(platform.platform()),
            to_hex(platform.release()),
        ]
        raw = "".join(parts)
        hashed = _sha256(raw)

        return hashed

    @staticmethod
    def verify(sample: str) -> bool:
        return Fingerprint.generate() == sample


def main():
    print("======================#=#======================")
    print("1. Generate Fingerprint\n2. Verify Fingerprint")

    choice = input().strip()
    if choice == "1":
        print(Fingerprint.generate())
    elif choice == "2":
        print("Which key would you like to verify?")
        match Fingerprint.verify(input().strip()):
            case True:
                print("The fingerprint entered matches with the device fingerprint.")
            case False:
                print("The fingerprint entered does not match with the device fingerprint.")

if __name__ == "__main__":
    main()