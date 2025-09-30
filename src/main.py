import sys
import os
from src.core.drive_manager import DriveManager
from src.core.wipe_engine import WipeEngine
from src.core.bootable_builder import BootableBuilder
from src.utils.crypto_utils import CryptoUtils

def main():
    print("\n=== SecureWipe-Pro CLI ===")

    # 1. Detect drives
    dm = DriveManager()
    drives = dm.detect_all_drives()

    if not drives:
        print("[WARNING] No drives detected!")
    else:
        print("\n[INFO] Detected Drives:")
        for d in drives:
            print(f" - {d}")

    # 2. Ask user if they want to wipe a drive
    choice = input("\nEnter drive path to wipe (or press Enter to skip): ").strip()
    if choice:
        we = WipeEngine(choice)

        # Check system drive safety
        if we._is_system_drive():
            print(f"[ERROR] Refusing to wipe system/OS drive: {choice}")
        else:
            confirm = input(f"[CONFIRM] Are you sure you want to wipe {choice}? (yes/no): ").lower()
            if confirm == "yes":
                we.quick_zero_fill()
            else:
                print("[INFO] Wipe cancelled by user.")

    # 3. Bootable USB creation
    make_usb = input("\nDo you want to create a bootable USB? (y/n): ").lower()
    if make_usb == "y":
        usb_path = input("Enter target USB device path (e.g., /dev/sdb): ").strip()
        builder = BootableBuilder(usb_path)
        builder.make_bootable()

    # 4. Crypto check (dummy cert feature)
    crypto = CryptoUtils(
        os.path.join("certificates", "private_key.pem"),
        os.path.join("certificates", "public_key.pem")
    )
    try:
        crypto.load_keys()
        sample_data = b"Test certificate for SecureWipe-Pro"
        sig = crypto.sign_data(sample_data)
        verified = crypto.verify_signature(sample_data, sig)
        print(f"\n[INFO] Wipe certificate verification status: {verified}")
    except Exception as e:
        print(f"[WARNING] Crypto test skipped: {e}")

    print("\n=== SecureWipe-Pro Finished ===")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[EXIT] User interrupted execution.")
        sys.exit(0)
