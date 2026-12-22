import glob, ssl, subprocess, sys, time

limit = int(sys.argv[1]) if len(sys.argv) > 1 else 30

for cert in sorted(glob.glob("*.crt")):
    out = subprocess.check_output(
        ["openssl", "x509", "-in", cert, "-noout", "-enddate"], text=True)
    end = out.strip().split("=", 1)[1]
    days = int((ssl.cert_time_to_seconds(end) - time.time()) // 86400)
    status = "EXPIRED" if days < 0 else "RENEW SOON" if days <= limit else "OK"
    print(f"{cert:22} {days:4} days left  {status}")
