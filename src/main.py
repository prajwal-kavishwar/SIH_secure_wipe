import sys
from core.drive_manager import DriveManager
from core.wipe_engine import WipeEngine
from core.bootable_builder import BootableBuilder

def main():
    print("=== SecureWipe-Pro Backend ===")

    # 1. Detect drives
    dm = DriveManager()
    drives = dm.detect_all_drives()
    print("\n[INFO] Detected Drives:")
    for d in drives:
        print(d)

    # 2. (Optional) Ask which drive to wipe (only for testing)
    if drives:
        safe_drives = [d for d in drives if dm.validate_safety(d)]
        if not safe_drives:
            print("[WARNING] No non-system drives available to wipe!")
        else:
            choice = input("\nEnter drive path to wipe (or press Enter to skip): ").strip()
            if choice:
                wipe = WipeEngine(choice)
                wipe.single_pass_wipe()

    # 3. Bootable USB creation (placeholder for Round 1)
    create_bootable = input("\nDo you want to create bootable USB? (y/n): ").lower()
    if create_bootable == "y":
        usb_path = input("Enter target USB device path (e.g., /dev/sdb): ").strip()
        builder = BootableBuilder(usb_path)
        builder.make_bootable()

    print("\n=== SecureWipe-Pro Finished ===")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[EXIT] User interrupted execution.")
        sys.exit(0)
