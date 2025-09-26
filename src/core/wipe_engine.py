import os
import subprocess

class WipeEngine:
    def __init__(self, drive_path):
        self.drive_path = drive_path

    def single_pass_wipe(self):
        """
        Perform a single-pass wipe using 'dd'.
        Overwrites the entire drive with random data.
        """
        print(f"\n[INFO] Starting single-pass wipe on {self.drive_path}...")
        try:
            # Command explanation:
            # if=/dev/urandom → input is random data
            # of=<drive> → output is the drive
            # bs=1M → block size 1 MB
            # status=progress → show progress
            cmd = [
                "sudo", "dd",
                "if=/dev/urandom",
                f"of={self.drive_path}",
                "bs=1M",
                "status=progress"
            ]

            subprocess.run(cmd, check=True)
            print(f"[SUCCESS] Drive {self.drive_path} wiped successfully.")
        except subprocess.CalledProcessError as e:
            print(f"[ERROR] Wiping failed: {e}")
        except Exception as e:
            print(f"[ERROR] Unexpected issue: {e}")

    def quick_zero_fill(self):
        """
        Faster alternative: overwrite with zeros.
        Less secure than random overwrite, but much faster.
        """
        print(f"\n[INFO] Starting zero-fill wipe on {self.drive_path}...")
        try:
            cmd = [
                "sudo", "dd",
                "if=/dev/zero",
                f"of={self.drive_path}",
                "bs=1M",
                "status=progress"
            ]
            subprocess.run(cmd, check=True)
            print(f"[SUCCESS] Drive {self.drive_path} zero-filled.")
        except Exception as e:
            print(f"[ERROR] Zero-fill failed: {e}")
