import sys
import os
from src.core.drive_manager import DriveManager
from src.core.wipe_engine import WipeEngine
from src.core.bootable_builder import BootableBuilder
from src.utils.crypto_utils import CryptoUtils

# ==============================
# Paths for dummy testing (VM safe)
# ==============================
TEST_DIR = "tests"
os.makedirs(TEST_DIR, exist_ok=True)

DUMMY_DRIVE = os.path.join(TEST_DIR, "dummy_drive.img")
DUMMY_USB = os.path.join(TEST_DIR, "dummy_usb.img")
ACTUAL_ISO = os.path.join("bootable", "base_iso", "F96-CE_4.iso")  # Your real ISO
PRIVATE_KEY = os.path.join("certificates", "private_key.pem")
PUBLIC_KEY = os.path.join("certificates", "public_key.pem")

# Create dummy files if not exist
if not os.path.exists(DUMMY_DRIVE):
    print("[INFO] Creating dummy drive file for testing...")
    with open(DUMMY_DRIVE, "wb") as f:
        f.write(os.urandom(10 * 1024 * 1024))  # 10 MB dummy drive

if not os.path.exists(DUMMY_USB):
    print("[INFO] Creating dummy USB file for testing...")
    with open(DUMMY_USB, "wb") as f:
        f.write(os.urandom(10 * 1024 * 1024))  # 10 MB dummy USB

# ==============================
# 1. Detect Drives
# ==============================
dm = DriveManager()
drives = dm.detect_all_drives()
print("\n[INFO] Detected Drives (VM safe test):")
for d in drives:
    print(d)

# ==============================
# 2. Wipe Engine
# ==============================
we = WipeEngine(DUMMY_DRIVE)
print(f"\n[INFO] Running single-pass wipe on dummy drive: {DUMMY_DRIVE}")
we.single_pass_wipe()  # Safe testing in VM

# ==============================
# 3. Bootable Builder
# ==============================
bb = BootableBuilder(DUMMY_USB, iso_path=ACTUAL_ISO)
print(f"\n[INFO] Creating dummy bootable USB: {DUMMY_USB}")
success = bb.make_bootable()
if success:
    print("[INFO] Bootable USB creation simulated successfully (dummy test).")
else:
    print("[ERROR] Bootable USB creation failed (check ISO path).")

# ==============================
# 4. Test CryptoUtils
# ==============================
crypto = CryptoUtils(PRIVATE_KEY, PUBLIC_KEY)
crypto.load_keys()
sample_data = b"Dummy wipe certificate for testing"
signature = crypto.sign_data(sample_data)
verified = crypto.verify_signature(sample_data, signature)
print(f"\n[INFO] Dummy certificate signature verified? {verified}")

# ==============================
# 5. Cleanup dummy files (optional)
# ==============================
for f in [DUMMY_DRIVE, DUMMY_USB]:
    if os.path.exists(f):
        os.remove(f)
        print(f"[INFO] Removed dummy file: {f}")

print("\n[INFO] Round 1 backend test complete! ✅")
