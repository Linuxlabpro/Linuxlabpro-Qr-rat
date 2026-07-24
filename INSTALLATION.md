# Complete Installation Guide - Step by Step

## For Termux Users (Android)

### Step 1: Update Termux

```bash
pkg update
pkg upgrade -y
```

### Step 2: Install Essential Packages

```bash
# Install Python
pkg install python3 -y

# Install pip
pkg install python-pip -y

# Install Git
pkg install git -y

# Install necessary build tools
pkg install build-essential -y

# Install image libraries
pkg install libjpeg-turbo -y
pkg install libpng -y

# Install curl and wget
pkg install curl wget -y
```

### Step 3: Clone the Repository

```bash
cd $HOME
git clone https://github.com/Linuxlabpro/Linuxlabpro-Qr-rat.git
cd Linuxlabpro-Qr-rat
```

### Step 4: Install Python Dependencies

```bash
# Upgrade pip first
pip install --upgrade pip

# Install requirements
pip install -r requirements.txt
```

If any package fails, install individually:

```bash
pip install qrcode==7.4.2
pip install Pillow==10.0.0
pip install requests==2.31.0
pip install pycryptodome==3.18.0
pip install flask==2.3.3
pip install flask-cors==4.0.0
```

### Step 5: Give Permissions

```bash
# Grant camera permission
termux-setup-storage

# Install camera support
pkg install termux-am -y
```

### Step 6: Run the Server

```bash
python3 server.py
```

---

## For Linux/Mac Users

### macOS

```bash
# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python3

# Install requirements
pip3 install -r requirements.txt

# Run
python3 server.py
```

### Linux (Ubuntu/Debian)

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python
sudo apt install python3 python3-pip -y

# Install development tools
sudo apt install build-essential -y

# Install image libraries
sudo apt install libjpeg-dev libpng-dev -y

# Clone and setup
git clone https://github.com/Linuxlabpro/Linuxlabpro-Qr-rat.git
cd Linuxlabpro-Qr-rat

# Install requirements
pip3 install -r requirements.txt

# Run
python3 server.py
```

### Linux (Arch/Manjaro)

```bash
sudo pacman -Syu
sudo pacman -S python python-pip
sudo pacman -S base-devel

git clone https://github.com/Linuxlabpro/Linuxlabpro-Qr-rat.git
cd Linuxlabpro-Qr-rat

pip install -r requirements.txt
python3 server.py
```

---

## For Windows Users

### Installation Steps

1. **Download Python**
   - Go to: https://www.python.org/downloads/
   - Download Python 3.11 or higher
   - ✅ Check "Add Python to PATH" during installation

2. **Open Command Prompt as Administrator**

3. **Clone Repository**
   ```cmd
   git clone https://github.com/Linuxlabpro/Linuxlabpro-Qr-rat.git
   cd Linuxlabpro-Qr-rat
   ```

4. **Install Dependencies**
   ```cmd
   pip install -r requirements.txt
   ```

5. **Run Server**
   ```cmd
   python server.py
   ```

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'qrcode'"

**Solution:**
```bash
pip install qrcode pillow --upgrade --force-reinstall
```

### Issue: "Permission Denied" in Termux

**Solution:**
```bash
chmod +x server.py
chmod +x client_android.py
python3 server.py
```

### Issue: "No module named 'email'"

**Solution:**
```bash
# This is built-in, try reinstalling Python
pkg install python3 --reinstall
```

### Issue: Port 5000 already in use

**Solution:**
```python
# Edit server.py
CONFIG = {
    'server_port': 8080,  # Change to different port
    ...
}
```

### Issue: Screenshot error on Android

**Solution:**
```bash
# Install required Android tools
pkg install termux-api -y
pkg install termux-tools -y
```

---

## Email Configuration (Gmail)

### Get Gmail App Password

1. Go to: https://myaccount.google.com/
2. Click "Security" on the left
3. Enable "2-Step Verification" if not enabled
4. Go to: https://myaccount.google.com/apppasswords
5. Select "Mail" and "Windows Computer" (or your device)
6. Click "Generate"
7. Copy the 16-character password

### Update in server.py

```python
CONFIG = {
    'email_user': 'your.email@gmail.com',
    'email_pass': 'aaaa bbbb cccc dddd',  # 16-char app password
    'target_email': '',  # Will be set during login
    ...
}
```

---

## Quick Start Commands

### One-Line Installation (Termux)

```bash
pkg update && pkg upgrade -y && pkg install python3 python3-pip git build-essential -y && cd $HOME && git clone https://github.com/Linuxlabpro/Linuxlabpro-Qr-rat.git && cd Linuxlabpro-Qr-rat && pip install -r requirements.txt && python3 server.py
```

### One-Line Installation (Linux)

```bash
sudo apt update && sudo apt install python3 python3-pip git build-essential -y && git clone https://github.com/Linuxlabpro/Linuxlabpro-Qr-rat.git && cd Linuxlabpro-Qr-rat && pip3 install -r requirements.txt && python3 server.py
```

---

## Verify Installation

```bash
# Check Python version
python3 --version

# Check pip packages
pip list | grep -E 'qrcode|Pillow|flask'

# Test QR generation
python3 -c "import qrcode; print('QR module OK')"

# Test Flask
python3 -c "import flask; print('Flask OK')"
```

---

## Next Steps

✅ Installation complete!  
✅ Run: `python3 server.py`  
✅ Choose option 1 or 2 in menu  
✅ Scan QR code with target device  
✅ Start controlling!  

---

## Support

If you face any issues:

1. Check Python version >= 3.8
2. Ensure all packages installed: `pip list`
3. Try reinstalling: `pip install -r requirements.txt --force-reinstall`
4. Check internet connection for email
5. Verify firewall allows port 5000
