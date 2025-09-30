import os
import random

class WipeEngine:
    """
    SecureWipe-Pro Wipe Engine
    Provides simple drive wiping methods (Round 1 version).
    """

    def __init__(self, drive_path: str):
        self.drive_path = drive_path

    def _is_system_drive(self) -> bool:
        """
        Detect if the given drive is a system/boot drive.
        - On Linux, usually /dev/sda
        - On Windows, usually C:\
        """
        # Linux check
        if self.drive_path in ["/dev/sda", "/dev/nvme0n1"]:
            return True

        # Windows check
        if self.drive_path.lower().startswith("c:"):
            return True

        return False

    def quick_zero_fill(self) -> bool:
        """
        Overwrite the drive with zeros (simple wipe).
        WARNING: This will erase data irreversibly.
        """
        if self._is_system_drive():
            print(f"[ERROR] Refusing to wipe system drive: {self.drive_path}")
            return False

        if not os.path.exists(self.drive_path):
            print(f"[ERROR] Target drive not found: {self.drive_path}")
            return False

        print(f"[INFO] Starting single-pass zero-fill wipe on {self.drive_path}...")

        try:
            with open(self.drive_path, "wb") as f:
                # Write zeros in chunks (1 MB each)
                chunk = bytes([0]) * 1024 * 1024
                size = os.path.getsize(self.drive_path)
                written = 0
                while written < size:
                    f.write(chunk)
                    written += len(chunk)
            print(f"[SUCCESS] {self.drive_path} wiped successfully (zero-fill).")
            return True
        except Exception as e:
            print(f"[ERROR] Wipe failed: {e}")
            return False


