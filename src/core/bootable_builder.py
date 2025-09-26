import subprocess
import os

class BootableBuilder:
    def __init__(self, usb_device):
        self.usb_device = usb_device
        self.base_iso = os.path.join(
            os.path.dirname(__file__),
            "../../bootable/base_iso/puppy.iso"  # Place your ISO here
        )

    def make_bootable(self):
        """
        Create a bootable USB from base Puppy Linux ISO.
        WARNING: This will erase the USB contents.
        """
        if not os.path.exists(self.base_iso):
            print(f"[ERROR] Base ISO not found at {self.base_iso}")
            return

        print(f"\n[INFO] Creating bootable USB on {self.usb_device} using {self.base_iso}")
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
        except subprocess.CalledProcessError as e:
            print(f"[ERROR] Bootable creation failed: {e}")
        except Exception as e:
            print(f"[ERROR] Unexpected error: {e}")
