import os
import shutil
import win32clipboard
import platform
import getpass
import subprocess
import time
from pathlib import Path

def get_dir_size(path):
    """Calculate the total size of a directory in bytes."""
    total_size = 0
    try:
        for item in path.rglob("*"):
            if item.is_file():
                total_size += item.stat().st_size
    except (PermissionError, OSError):
        pass
    return total_size

def format_size(size):
    """Convert bytes to human-readable format."""
    for unit in ["B", "KB", "MB", "GB"]:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024
    return f"{size:.2f} TB"

def clear_temp_files(verbose=False):
    """Clear system temporary files and show space before/after."""
    system = platform.system()
    temp_dirs = []

    if system == "Windows":
        temp_dirs = [
            Path(os.environ.get("TEMP", r"C:\Windows\Temp")),
            Path(os.environ.get("LOCALAPPDATA", r"C:\Users\{}\AppData\Local").format(getpass.getuser())) / "Temp",
            Path(os.environ.get("SYSTEMROOT", r"C:\Windows")) / "Temp"
        ]
    elif system == "Linux":
        temp_dirs = [Path("/tmp"), Path.home() / ".cache"]
    elif system == "Darwin":
        temp_dirs = [Path.home() / "Library/Caches", Path("/private/var/tmp"), Path("/tmp")]

    total_before = 0
    for temp_dir in temp_dirs:
        if temp_dir.exists():
            total_before += get_dir_size(temp_dir)
    
    if verbose:
        print(f"Temp files size before: {format_size(total_before)}")

    for temp_dir in temp_dirs:
        if temp_dir.exists():
            for item in temp_dir.iterdir():
                try:
                    if item.is_file():
                        item.unlink()
                    elif item.is_dir():
                        shutil.rmtree(item, ignore_errors=True)
                except (PermissionError, OSError):
                    continue

    total_after = 0
    for temp_dir in temp_dirs:
        if temp_dir.exists():
            total_after += get_dir_size(temp_dir)
    
    if verbose:
        print(f"Temp files size after: {format_size(total_after)}")
        print(f"Space freed: {format_size(total_before - total_after)}")
    return total_before - total_after

def clear_browser_cache(verbose=False):
    """Clear browser cache only (no cookies or history)."""
    system = platform.system()
    user_home = Path.home()
    cache_paths = []

    if system == "Windows":
        cache_paths = [
            user_home / "AppData/Local/Google/Chrome/User Data/Default/Cache",
            user_home / "AppData/Local/Mozilla/Firefox/Profiles",
            user_home / "AppData/Local/Microsoft/Edge/User Data/Default/Cache"
        ]
    elif system == "Linux":
        cache_paths = [
            user_home / ".cache/google-chrome/Default/Cache",
            user_home / ".cache/mozilla/firefox",
            user_home / ".cache/microsoft-edge/Default/Cache"
        ]
    elif system == "Darwin":
        cache_paths = [
            user_home / "Library/Caches/Google/Chrome/Default/Cache",
            user_home / "Library/Caches/Firefox/Profiles",
            user_home / "Library/Caches/Microsoft/Edge/Default/Cache"
        ]

    total_before = 0
    for cache_path in cache_paths:
        if cache_path.exists():
            total_before += get_dir_size(cache_path)

    if verbose:
        print(f"Browser cache size before: {format_size(total_before)}")

    # Clear browser cache directories
    for cache_path in cache_paths:
        if cache_path.exists():
            try:
                if cache_path.is_dir():
                    # For Firefox, we need to find profile directories
                    if "Firefox" in str(cache_path) or "firefox" in str(cache_path):
                        for profile in cache_path.iterdir():
                            if profile.is_dir():
                                cache_dir = profile / "cache2"
                                if cache_dir.exists():
                                    shutil.rmtree(cache_dir, ignore_errors=True)
                    else:
                        # For Chrome and Edge
                        shutil.rmtree(cache_path, ignore_errors=True)
            except (PermissionError, OSError):
                continue

    total_after = 0
    for cache_path in cache_paths:
        if cache_path.exists():
            total_after += get_dir_size(cache_path)

    if verbose:
        print(f"Browser cache size after: {format_size(total_after)}")
        print(f"Space freed: {format_size(total_before - total_after)}")
    return total_before - total_after

def clear_clipboard(verbose=False):
    """Clear the system clipboard."""
    system = platform.system()
    if system == "Windows":
        try:
            win32clipboard.OpenClipboard()
            win32clipboard.EmptyClipboard()
            win32clipboard.CloseClipboard()
        except Exception:
            pass
    elif system == "Linux":
        try:
            subprocess.run(["xclip", "-selection", "clipboard"], input=b"", check=True)
        except Exception:
            pass
    elif system == "Darwin":
        try:
            subprocess.run(["pbcopy"], input=b"", check=True)
        except Exception:
            pass
    if verbose:
        print("Clipboard cleared.")
    return 0  # Clipboard doesn't have measurable disk space

def clear_recent_files(verbose=False):
    """Clear recent files list and show space before/after."""
    system = platform.system()
    recent_path = None
    if system == "Windows":
        recent_path = Path(os.environ.get("APPDATA", r"C:\Users\{}\AppData\Roaming").format(getpass.getuser())) / "Microsoft/Windows/Recent"
    elif system == "Linux":
        recent_path = Path.home() / ".local/share/recently-used.xbel"
    elif system == "Darwin":
        recent_path = Path.home() / "Library/Preferences/com.apple.recentitems.plist"

    total_before = get_dir_size(recent_path) if recent_path and recent_path.exists() else 0
    if verbose and recent_path:
        print(f"Recent files size before: {format_size(total_before)}")

    if recent_path and recent_path.exists():
        try:
            if recent_path.is_file():
                recent_path.unlink(missing_ok=True)
            elif recent_path.is_dir():
                shutil.rmtree(recent_path, ignore_errors=True)
        except (PermissionError, OSError):
            pass

    total_after = get_dir_size(recent_path) if recent_path and recent_path.exists() else 0
    if verbose:
        print(f"Recent files size after: {format_size(total_after)}")
        print(f"Space freed: {format_size(total_before - total_after)}")
    return total_before - total_after

def clear_dns_cache(verbose=False):
    """Flush DNS cache."""
    system = platform.system()
    if system == "Windows":
        try:
            subprocess.run(["ipconfig", "/flushdns"], check=True, capture_output=True)
        except Exception:
            pass
    elif system == "Linux":
        try:
            subprocess.run(["systemctl", "restart", "systemd-resolved"], check=True, capture_output=True)
        except Exception:
            try:
                subprocess.run(["/etc/rc.d/init.d/nscd", "restart"], check=True, capture_output=True)
            except Exception:
                pass
    elif system == "Darwin":
        try:
            subprocess.run(["killall", "-HUP", "mDNSResponder"], check=True, capture_output=True)
        except Exception:
            pass
    if verbose:
        print("DNS cache flushed.")
    return 0  # DNS cache doesn't have measurable disk space

def clear_thumbnail_cache(verbose=False):
    """Clear thumbnail cache on Windows and show space before/after."""
    total_before = 0
    if platform.system() == "Windows":
        thumbcache_path = Path(os.environ.get("LOCALAPPDATA", r"C:\Users\{}\AppData\Local").format(getpass.getuser())) / "Microsoft/Windows/Explorer"
        if thumbcache_path.exists():
            total_before = get_dir_size(thumbcache_path)
            if verbose:
                print(f"Thumbnail cache size before: {format_size(total_before)}")

            for file in thumbcache_path.glob("thumbcache_*.db"):
                try:
                    file.unlink()
                except (PermissionError, OSError):
                    pass

        total_after = get_dir_size(thumbcache_path) if thumbcache_path.exists() else 0
        if verbose:
            print(f"Thumbnail cache size after: {format_size(total_after)}")
            print(f"Space freed: {format_size(total_before - total_after)}")
        return total_before - total_after
    return 0

def get_user_selection():
    """Prompt user to select cleanup tasks."""
    print("\nQuick Cache & Temp Cleaner")
    print("Select tasks to perform (y/n):")
    tasks = {
        "temp": input("Clear system temp files? [y/n]: ").lower() == 'y',
        "browser_cache": input("Clear browser cache only? [y/n]: ").lower() == 'y',
        "clipboard": input("Clear clipboard? [y/n]: ").lower() == 'y',
        "recent": input("Clear recent files list? [y/n]: ").lower() == 'y',
        "dns": input("Flush DNS cache? [y/n]: ").lower() == 'y',
        "thumbnails": input("Clear thumbnail cache (Windows only)? [y/n]: ").lower() == 'y',
    }
    verbose = input("Enable verbose output? [y/n]: ").lower() == 'y'
    return tasks, verbose

def main():
    tasks, verbose = get_user_selection()
    
    print("\nStarting cache and temp cleanup...")
    total_freed = 0
    
    if tasks["temp"]:
        total_freed += clear_temp_files(verbose)
    if tasks["browser_cache"]:
        total_freed += clear_browser_cache(verbose)
    if tasks["recent"]:
        total_freed += clear_recent_files(verbose)
    if tasks["dns"]:
        total_freed += clear_dns_cache(verbose)
    if tasks["thumbnails"]:
        total_freed += clear_thumbnail_cache(verbose)
    
    print(f"\nCache and temp cleanup completed.")
    if verbose and total_freed > 0:
        print(f"Total space freed: {format_size(total_freed)}")

if __name__ == "__main__":
    main()