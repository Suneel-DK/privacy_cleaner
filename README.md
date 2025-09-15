# Cache & Temp Files Cleaner

A lightweight, cross-platform Python tool for safely cleaning temporary files and browser cache to free up disk space without touching personal data.

## Features

- **System Temp Files**: Clears temporary files from system and user temp directories
- **Browser Cache Only**: Removes cache files from Chrome, Firefox, and Edge (preserves cookies, history, passwords)
- **Recent Files**: Clears recent files list maintained by the operating system
- **DNS Cache**: Flushes DNS resolver cache
- **Thumbnail Cache**: Removes Windows thumbnail cache files
- **Space Reporting**: Shows disk space freed by cleanup operations

## What This Tool Does NOT Do

- ❌ Delete browser cookies or login sessions
- ❌ Clear browsing history
- ❌ Remove saved passwords
- ❌ Delete personal files or documents
- ❌ Access clipboard data

## Supported Platforms

- **Windows** (7, 8, 10, 11)
- **Linux** (Ubuntu, Debian, CentOS, etc.)
- **macOS** (Mac OS X 10.9+)

## Requirements

### Python Version
- Python 3.6 or higher

### Dependencies
No external dependencies required! The tool uses only Python standard library modules.

## Installation

1. Download the script `privacy_cleaner.py`
2. No additional packages to install
3. Make executable (Linux/macOS):
   ```bash
   chmod +x privacy_cleaner.py
   ```

## Usage

### Interactive Mode
Run the script and select which cleanup tasks to perform:
```bash
python privacy_cleaner.py
```

The script will prompt you to choose:
- Clear system temp files? [y/n]
- Clear browser cache only? [y/n]
- Clear recent files list? [y/n]
- Flush DNS cache? [y/n]
- Clear thumbnail cache (Windows only)? [y/n]
- Enable verbose output? [y/n]

### Example Output
```
Cache & Temp Files Cleaner
Select tasks to perform (y/n):
Clear system temp files? [y/n]: y
Clear browser cache only? [y/n]: y
Clear recent files list? [y/n]: y
Flush DNS cache? [y/n]: y
Clear thumbnail cache (Windows only)? [y/n]: y
Enable verbose output? [y/n]: y

Starting cache and temp cleanup...
Temp files size before: 245.67 MB
Temp files size after: 12.34 MB
Space freed: 233.33 MB
Browser cache size before: 156.78 MB
Browser cache size after: 0.00 B
Space freed: 156.78 MB
Recent files size before: 2.45 MB
Recent files size after: 0.00 B
Space freed: 2.45 MB
DNS cache flushed.
Thumbnail cache size before: 23.45 MB
Thumbnail cache size after: 0.00 B
Space freed: 23.45 MB

Cache and temp cleanup completed.
Total space freed: 416.01 MB
```

## What Gets Cleaned

### System Temporary Files
- **Windows**: `%TEMP%`, `%LOCALAPPDATA%\Temp`, `%SYSTEMROOT%\Temp`
- **Linux**: `/tmp`, `~/.cache`
- **macOS**: `~/Library/Caches`, `/private/var/tmp`, `/tmp`

### Browser Cache Only
| Browser | Cache | Cookies | History | Passwords |
|---------|-------|---------|---------|-----------|
| Chrome  | ✓     | ❌      | ❌      | ❌        |
| Firefox | ✓     | ❌      | ❌      | ❌        |
| Edge    | ✓     | ❌      | ❌      | ❌        |

### Recent Files
- **Windows**: `%APPDATA%\Microsoft\Windows\Recent`
- **Linux**: `~/.local/share/recently-used.xbel`
- **macOS**: `~/Library/Preferences/com.apple.recentitems.plist`

### DNS Cache
- **Windows**: `ipconfig /flushdns`
- **Linux**: `systemctl restart systemd-resolved` or nscd restart
- **macOS**: `killall -HUP mDNSResponder`

### Thumbnail Cache
- **Windows**: `%LOCALAPPDATA%\Microsoft\Windows\Explorer\thumbcache_*.db`

## Safety Features

- **Non-Destructive**: Only removes temporary files and cache, never personal data
- **Error Handling**: Continues operation even if some files cannot be accessed
- **Permission-Safe**: Gracefully handles permission errors without crashing
- **Cross-Platform**: Automatically detects OS and uses appropriate file paths
- **No Personal Data**: Preserves all cookies, history, passwords, and personal files

## Performance Benefits

- Frees up disk space by removing unnecessary temporary files
- Can improve browser performance by clearing old cache
- Helps system performance by removing accumulated temp files
- No impact on your browsing experience or saved data

## Limitations

- Some system files may require administrator privileges to clean
- Browsers should be closed for optimal cache cleaning
- DNS cache flushing may require elevated privileges on some systems
- Firefox profile detection uses simplified logic

## Security & Privacy

- **Zero Personal Data Access**: Tool cannot see or access personal browsing data
- **Local Operation**: Everything runs locally, no data sent anywhere
- **Open Source**: Code is fully transparent and auditable
- **Safe by Design**: Impossible to accidentally delete important files

## Troubleshooting

### Permission Errors
- Run as administrator (Windows) or with sudo (Linux/macOS)
- Close all browsers before running the tool

### No Space Freed
- Ensure browsers are closed completely
- Check if temp directories exist and contain files
- Run with verbose mode to see detailed cleanup information

### Cache Not Clearing
- Verify browsers are installed in default locations
- Close browser completely before running cleanup
- Some browsers may recreate cache directories immediately

## Use Cases

- **Regular Maintenance**: Run weekly to keep system clean
- **Disk Space Recovery**: When running low on storage
- **Performance Boost**: Clear accumulated cache for better browser speed
- **System Cleanup**: Before important tasks or presentations
- **Automated Scripts**: Can be integrated into maintenance routines

## Contributing

Issues, suggestions, and improvements are welcome! This tool is designed to be simple, safe, and effective.

## License

Open source and available under the MIT License.

## Changelog

### Version 2.0
- Removed clipboard cleaning functionality
- Removed all personal browser data deletion
- Simplified to cache and temp files only
- No external dependencies required
- Enhanced safety features