import os
import subprocess

class BootableBuilder:
    def __init__(self, usb_device, iso_path=None):
        self.usb_device = usb_device
        # Use provided ISO path for testing, else default to actual Puppy ISO
        self.base_iso = iso_path or os.path.join(
            os.path.dirname(__file__),
            "bootable/base_iso/F96-CE_4.iso"  # Point to your downloaded ISO
        )

    def make_bootable(self):
        """
        Create a bootable USB from ISO.
        WARNING: Will overwrite the target device!
        Returns True on success, False on error.
        """
        if not os.path.exists(self.base_iso):
            print(f"[ERROR] Base ISO not found at {self.base_iso}")
            return False

        if not os.path.exists(self.usb_device):
            print(f"[ERROR] Target device not found: {self.usb_device}")
            return False

        print(f"[INFO] Creating bootable USB on {self.usb_device} using {self.base_iso}")
        try:
            cmd = [
                "sudo", "dd",
                f"if={self.base_iso}",
                f"of={self.usb_device}",
                "bs=4M",
                "status=progress",
                "oflag=sync"
            ]
            subprocess.run(cmd, check=True)
            print(f"[SUCCESS] Bootable USB created on {self.usb_device}")
            return True
        except subprocess.CalledProcessError as e:
            print(f"[ERROR] Bootable creation failed: {e}")
            return False
        except Exception as e:
            print(f"[ERROR] Unexpected error: {e}")
            return False
