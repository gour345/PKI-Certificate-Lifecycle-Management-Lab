import glob
import ssl
import subprocess
import sys
import time

limit = int(sys.argv[1]) if len(sys.argv) > 1 else 30

for cert in sorted(glob.glob("*.crt")):
    output = subprocess.check_output(
        ["openssl", "x509", "-in", cert, "-noout", "-enddate"],
        text=True
    )

    end = output.strip().split("=", 1)[1]
    remaining = ssl.cert_time_to_seconds(end) - time.time()
    days = int(remaining // 86400)

    cmd = ["openssl", "verify", "-CAfile", "ca.crt",
           "-no-CApath", "-no-CAstore"]

    if cert == "ca.crt":
        cmd += ["-check_ss_sig"]
    else:
        if cert != "int.crt":
            cmd += ["-untrusted", "int.crt"]
        cmd += ["-CRLfile", "combined.crl",
                "-crl_check", "-crl_check_all"]

    result = subprocess.run(
        cmd + [cert], capture_output=True, text=True
    )

    details = (result.stdout + result.stderr).lower()

    if "certificate revoked" in details:
        status = "REVOKED"
    elif remaining <= 0:
        status = "EXPIRED"
    elif result.returncode != 0:
        status = "VALIDATION FAILED"
    elif cert == "ca.crt":
        status = "LAB TRUST ANCHOR"
    elif days <= limit:
        status = "RENEW SOON"
    else:
        status = "VALID"

    print(f"{cert:24} {days:4} days left  {status}")

    if status == "VALIDATION FAILED":
        print(result.stderr.strip())
