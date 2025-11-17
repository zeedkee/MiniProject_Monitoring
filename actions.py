import subprocess, shutil, os, glob, time

def is_service_active(name):
    p = subprocess.run(["systemctl", "is-active", name], capture_output=True, text=True)
    return p.stdout.strip() == "active"

def restart_service(name):
    subprocess.run(["sudo", "systemctl", "restart", name])
    return is_service_active(name)

def cleanup_path(path, older_than_days=2):
    cutoff = time.time() - older_than_days*86400
    removed = 0
    for f in glob.glob(os.path.join(path, "*")):
        try:
            if os.path.getmtime(f) < cutoff:
                if os.path.isdir(f):
                    shutil.rmtree(f)
                else:
                    os.remove(f)
                removed += 1
        except Exception:
            pass
    return removed
