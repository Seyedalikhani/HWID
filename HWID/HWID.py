import uuid
import hashlib
import subprocess


# -----------------------------
#   HARDWARE INFO FUNCTIONS
# -----------------------------
def get_disk_serial():
    """Get disk serial number (Windows WMIC)"""
    try:
        output = subprocess.check_output("wmic diskdrive get SerialNumber", shell=True)
        serial = output.decode().split("\n")[1].strip()
        return serial
    except:
        return "unknown"


def get_mac():
    """Get MAC address"""
    return hex(uuid.getnode())


def get_system_uuid():
    """Get system UUID"""
    try:
        output = subprocess.check_output("wmic csproduct get uuid", shell=True)
        uuid_value = output.decode().split("\n")[1].strip()
        return uuid_value
    except:
        return "unknown"


# -----------------------------
#   HWID GENERATION
# -----------------------------
def generate_hwid():
    """Combine hardware data and make a SHA-256 fingerprint"""
    data = get_disk_serial() + get_mac() + get_system_uuid()
    return hashlib.sha256(data.encode()).hexdigest()


# -----------------------------
#   LICENSE GENERATION
# -----------------------------
def make_license(hwid):
    """Generate license for a given HWID using a secret key"""
    key = "MY_SECRET_KEY"   # 🔒 Change this to your own private key!
    return hashlib.sha256((hwid + key).encode()).hexdigest()


# -----------------------------
#   DEMO OUTPUT
# -----------------------------
if __name__ == "__main__":
    hwid = generate_hwid()
    print("HWID:", hwid)

    # Example: generate license for the SAME HWID
    license_key = make_license(hwid)
    print("Generated License:", license_key)
