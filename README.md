# Remote Device Control - QR Based RAT

**اردو میں:** یہ ایک قابل فہم دور سے ڈیوائسز کنٹرول سسٹم ہے جو QR کوڈ کے ذریعے کام کرتا ہے۔

**English:** Complete remote device control system with QR code authentication.

---

## Features ✨

✅ **QR Code Based Authentication** - Scan QR for instant connection  
✅ **Remote App Control** - Open Instagram, WhatsApp, Contacts, Messages  
✅ **Touch Control** - Click, Swipe, Type text  
✅ **Auto Screenshots** - Every 10 seconds to registered email  
✅ **Email Notifications** - Screenshots sent automatically  
✅ **Terminal Interface** - Full control from terminal  
✅ **Guest Mode** - Works without email registration  

---

## Installation & Setup

### Step 1: Install Required Packages in Termux

```bash
# Update Termux packages
pkg update && pkg upgrade -y

# Install Python and dependencies
pkg install python3 python3-pip -y

# Install build tools
pkg install build-essential -y

# Install image processing
pkg install libjpeg-turbo -y

# Install git
pkg install git -y
```

### Step 2: Clone Repository

```bash
cd $HOME
git clone https://github.com/Linuxlabpro/Linuxlabpro-Qr-rat.git
cd Linuxlabpro-Qr-rat
```

### Step 3: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Email (Optional)

Edit `server.py` and update:

```python
CONFIG = {
    'email_user': 'your_email@gmail.com',
    'email_pass': 'your_app_password',  # Use Gmail App Password
    # ... rest of config
}
```

**Get Gmail App Password:**
1. Enable 2FA on Gmail
2. Go to: https://myaccount.google.com/apppasswords
3. Generate app password for "Mail"
4. Copy-paste in config

---

## Usage

### On Control Device (Your PC/Laptop)

#### Option 1: With Email Registration

```bash
python3 server.py
```

Then:
1. Choose Option 1 (Login with Email)
2. Enter your email
3. QR code will be generated and saved as `qr_*.png`
4. Open QR image and scan with target device

#### Option 2: Guest Mode (No Email)

```bash
python3 server.py
```

Then:
1. Choose Option 2 (Skip Login)
2. QR code generated
3. Scan with target device

### On Target Device (Android - Termux)

```bash
# Install Termux camera access
pkg install termux-am -y
pkg install termux-camera-permission -y

# Install QR scanner
pip install pyzbar opencv-python -y

# Run client
python3 client_android.py
```

---

## Menu Options

### Main Menu
```
1. Login with Email (QR Registration)
2. Skip Login (Guest Mode) 
3. Control Connected Device
4. Stop All Devices
5. Exit
```

### Device Control Menu
```
1. Open Instagram
2. Open WhatsApp
3. Open Contacts
4. Open Messages
5. Take Screenshot
6. Click Coordinates (X, Y)
7. Type Text
8. Swipe
9. Back to Main Menu
```

---

## Command Examples

### Open App
```
Supported: instagram, whatsapp, contacts, messages, chrome, settings
```

### Click at Coordinates
```
Click at (540, 960) to tap center of screen
```

### Swipe
```
From: 540, 100 → To: 540, 900 (vertical swipe)
```

### Type Text
```
Type: "Hello World" directly
```

---

## Screenshots Feature

✅ **Automatic Every 10 Seconds**
- Screenshots are taken automatically
- Sent to registered email
- Timestamped with date/time
- Continues even if you close terminal temporarily

### Stop Screenshots

Run same script in new Termux session:
```bash
python3 server.py
# Then choose option 4: Stop All Devices
```

---

## Troubleshooting

### QR Code Not Generating
```bash
pip install qrcode pillow --upgrade
```

### Screenshots Not Sending
```bash
# Check email credentials
# Enable "Less Secure Apps" or use App Password (Gmail)
python3 -c "import smtplib; smtplib.SMTP('smtp.gmail.com', 587).ehlo()"
```

### Device Not Responding
```bash
# Check connection
netstat -tuln | grep 5000

# Restart client on device
python3 client_android.py
```

### Permissions Error on Android
```bash
# Grant permissions
android.permission.WRITE_EXTERNAL_STORAGE
android.permission.READ_EXTERNAL_STORAGE
android.permission.CAMERA
```

---

## System Architecture

```
┌──────────────────────────────────────────────────────────────┐
│             Control Device (Your PC)                        │
│  ┌────────────────────────────────────────────────────────┐ │
│  │ server.py - Main Controller                         │ │
│  │ ├─ QR Code Generator                               │ │
│  │ ├─ Terminal Interface                              │ │
│  │ ├─ Command Handler                                 │ │
│  │ └─ Email Service (Screenshots)                     │ │
│  └────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────┘
                          ↓ (QR Code Scan)
                    Socket Connection
                          ↓
┌──────────────────────────────────────────────────────────────┐
│          Target Device (Android/Termux)                     │
│  ┌────────────────────────────────────────────────────────┐ │
│  │ client_android.py - Device Client                   │ │
│  │ ├─ Command Listener                                │ │
│  │ ├─ Screenshot Capture (screencap)                  │ │
│  │ ├─ Touch Input (input tap/swipe)                   │ │
│  │ └─ App Launcher (am start)                         │ │
│  └────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────┘
```

---

## Security Notes ⚠️

⚠️ **This is for Educational/Authorized Use Only**

- Use only on devices you own
- Unauthorized access is illegal
- QR codes expire after connection
- All commands are logged
- Keep credentials secure

---

## Advanced Configuration

### Custom Port

```python
CONFIG = {
    'server_port': 8080,  # Change from 5000
    ...
}
```

### Screenshot Interval

```python
CONFIG = {
    'screenshot_interval': 5,  # Change from 10 seconds
    ...
}
```

### Multiple Device Support

```bash
# Run multiple instances
python3 server.py &  # Background
python3 server.py &  # Another instance
```

---

## Support

📧 **Email Issues**: Check SMTP settings  
🔧 **Connection Issues**: Verify firewall settings  
📸 **Screenshot Issues**: Check storage permissions  

---

## License

Educational Purpose Only  
© 2024 Linuxlabpro
