#!/usr/bin/env python3
"""
Remote Device Control Server
QR Code based device control with automatic screenshot capture
"""

import os
import json
import socket
import threading
import subprocess
import time
import smtplib
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email import encoders
import qrcode
from http.server import HTTPServer, SimpleHTTPRequestHandler
import socketserver
import uuid

# Configuration
CONFIG = {
    'server_port': 5000,
    'screenshot_interval': 10,  # seconds
    'email_user': '',
    'email_pass': '',
    'target_email': '',
    'devices': {},
    'active_sessions': {}
}

class DeviceHandler:
    """Handles connected device operations"""
    
    def __init__(self, device_id, email, auth_token):
        self.device_id = device_id
        self.email = email
        self.auth_token = auth_token
        self.socket = None
        self.screenshot_thread = None
        self.is_active = True
        self.last_screenshot_time = 0
        
    def connect_socket(self, sock):
        self.socket = sock
        
    def take_screenshot(self):
        """Take screenshot from device"""
        if not self.socket:
            return False
            
        try:
            # Send screenshot command
            command = json.dumps({'action': 'screenshot', 'auth': self.auth_token})
            self.socket.send(command.encode())
            
            # Receive screenshot
            response = self.socket.recv(1024*1024)  # 1MB
            
            return response
        except Exception as e:
            print(f"Screenshot error: {e}")
            return False
    
    def send_command(self, command_data):
        """Send command to device"""
        if not self.socket:
            return False
            
        try:
            cmd = json.dumps(command_data)
            self.socket.send(cmd.encode())
            return True
        except Exception as e:
            print(f"Command error: {e}")
            return False
    
    def start_screenshot_loop(self):
        """Start automatic screenshot capture"""
        def screenshot_worker():
            while self.is_active:
                try:
                    screenshot = self.take_screenshot()
                    if screenshot:
                        self.send_to_email(screenshot)
                    time.sleep(CONFIG['screenshot_interval'])
                except Exception as e:
                    print(f"Screenshot loop error: {e}")
                    
        self.screenshot_thread = threading.Thread(target=screenshot_worker, daemon=True)
        self.screenshot_thread.start()
    
    def send_to_email(self, image_data):
        """Send screenshot to registered email"""
        try:
            if not CONFIG['email_user'] or not CONFIG['email_pass']:
                print("Email not configured")
                return
                
            msg = MIMEMultipart()
            msg['From'] = CONFIG['email_user']
            msg['To'] = self.email
            msg['Subject'] = f"Device Screenshot - {self.device_id} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            
            # Save image
            timestamp = int(time.time())
            filename = f"screenshot_{timestamp}.png"
            with open(filename, 'wb') as f:
                f.write(image_data)
            
            # Attach image
            with open(filename, 'rb') as attachment:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(attachment.read())
                encoders.encode_base64(part)
                part.add_header('Content-Disposition', f'attachment; filename= {filename}')
                msg.attach(part)
            
            # Send email
            with smtplib.SMTP('smtp.gmail.com', 587) as server:
                server.starttls()
                server.login(CONFIG['email_user'], CONFIG['email_pass'])
                server.send_message(msg)
            
            # Clean up
            os.remove(filename)
            print(f"Screenshot sent to {self.email}")
            
        except Exception as e:
            print(f"Email error: {e}")
    
    def stop(self):
        """Stop device session"""
        self.is_active = False
        if self.socket:
            try:
                self.socket.close()
            except:
                pass

class QRCodeGenerator:
    """Generate QR codes for device pairing"""
    
    @staticmethod
    def generate(device_id, auth_token, server_ip, server_port):
        data = {
            'device_id': device_id,
            'token': auth_token,
            'server': f'{server_ip}:{server_port}'
        }
        
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(json.dumps(data))
        qr.make(fit=True)
        
        img = qr.make_image(fill_color='black', back_color='white')
        filename = f'qr_{device_id}.png'
        img.save(filename)
        print(f"QR Code generated: {filename}")
        
        return filename

class CommandHandler:
    """Handle device commands"""
    
    @staticmethod
    def execute(device_handler, command):
        """
        Execute command on device
        Commands:
        - open_app: {'action': 'open_app', 'app': 'instagram'}
        - click: {'action': 'click', 'x': 100, 'y': 200}
        - type: {'action': 'type', 'text': 'hello'}
        - swipe: {'action': 'swipe', 'from': [100, 200], 'to': [300, 400]}
        """
        return device_handler.send_command(command)

class TerminalInterface:
    """Terminal UI for control"""
    
    @staticmethod
    def show_menu():
        print("\n" + "="*50)
        print("   REMOTE DEVICE CONTROL - MAIN MENU")
        print("="*50)
        print("1. Login with Email (QR Registration)")
        print("2. Skip Login (Guest Mode)")
        print("3. Control Connected Device")
        print("4. Stop All Devices")
        print("5. Exit")
        print("="*50)
    
    @staticmethod
    def show_control_menu():
        print("\n" + "="*50)
        print("   DEVICE CONTROL MENU")
        print("="*50)
        print("1. Open Instagram")
        print("2. Open WhatsApp")
        print("3. Open Contacts")
        print("4. Open Messages")
        print("5. Take Screenshot")
        print("6. Click Coordinates (X, Y)")
        print("7. Type Text")
        print("8. Swipe")
        print("9. Back to Main Menu")
        print("="*50)
    
    @staticmethod
    def login_with_email():
        print("\n" + "-"*50)
        email = input("Enter your email: ").strip()
        CONFIG['target_email'] = email
        
        # Generate device ID and token
        device_id = str(uuid.uuid4())[:8]
        auth_token = str(uuid.uuid4())
        
        # Generate QR code
        qr_file = QRCodeGenerator.generate(device_id, auth_token, '192.168.1.1', 5000)
        
        print(f"\n✓ Device ID: {device_id}")
        print(f"✓ Auth Token: {auth_token}")
        print(f"✓ QR Code saved: {qr_file}")
        print("\nScan the QR code with your target device camera!")
        print(f"Screenshots will be sent to: {email}")
        
        return device_id, auth_token
    
    @staticmethod
    def guest_mode():
        print("\nGuest mode enabled - no email registration")
        device_id = str(uuid.uuid4())[:8]
        auth_token = str(uuid.uuid4())
        qr_file = QRCodeGenerator.generate(device_id, auth_token, '192.168.1.1', 5000)
        
        print(f"\n✓ Device ID: {device_id}")
        print(f"✓ QR Code saved: {qr_file}")
        
        return device_id, auth_token
    
    @staticmethod
    def control_device(device_handler):
        while True:
            TerminalInterface.show_control_menu()
            choice = input("Select option: ").strip()
            
            if choice == '1':
                device_handler.send_command({'action': 'open_app', 'app': 'instagram'})
                print("Opening Instagram...")
            elif choice == '2':
                device_handler.send_command({'action': 'open_app', 'app': 'whatsapp'})
                print("Opening WhatsApp...")
            elif choice == '3':
                device_handler.send_command({'action': 'open_app', 'app': 'contacts'})
                print("Opening Contacts...")
            elif choice == '4':
                device_handler.send_command({'action': 'open_app', 'app': 'messages'})
                print("Opening Messages...")
            elif choice == '5':
                print("Taking screenshot...")
                device_handler.take_screenshot()
            elif choice == '6':
                try:
                    x = int(input("Enter X coordinate: "))
                    y = int(input("Enter Y coordinate: "))
                    device_handler.send_command({'action': 'click', 'x': x, 'y': y})
                    print(f"Clicked at ({x}, {y})")
                except ValueError:
                    print("Invalid coordinates!")
            elif choice == '7':
                text = input("Enter text to type: ")
                device_handler.send_command({'action': 'type', 'text': text})
                print("Text typed...")
            elif choice == '8':
                try:
                    fx = int(input("From X: "))
                    fy = int(input("From Y: "))
                    tx = int(input("To X: "))
                    ty = int(input("To Y: "))
                    device_handler.send_command({'action': 'swipe', 'from': [fx, fy], 'to': [tx, ty]})
                    print("Swiped...")
                except ValueError:
                    print("Invalid coordinates!")
            elif choice == '9':
                break
            else:
                print("Invalid option!")

def main():
    """Main application loop"""
    print("\n" + "#"*50)
    print("# REMOTE DEVICE CONTROL SYSTEM v1.0")
    print("# QR Code Based Control")
    print("#"*50)
    
    device_handler = None
    
    while True:
        TerminalInterface.show_menu()
        choice = input("Select option: ").strip()
        
        if choice == '1':
            device_id, auth_token = TerminalInterface.login_with_email()
            device_handler = DeviceHandler(device_id, CONFIG['target_email'], auth_token)
            # Start screenshot loop
            device_handler.start_screenshot_loop()
            print("\nWaiting for device connection...")
            time.sleep(2)
        
        elif choice == '2':
            device_id, auth_token = TerminalInterface.guest_mode()
            device_handler = DeviceHandler(device_id, 'guest@localhost', auth_token)
            device_handler.start_screenshot_loop()
            print("\nWaiting for device connection...")
            time.sleep(2)
        
        elif choice == '3':
            if device_handler and device_handler.is_active:
                TerminalInterface.control_device(device_handler)
            else:
                print("\n✗ No device connected! Please register first.")
        
        elif choice == '4':
            print("\nStopping all devices...")
            if device_handler:
                device_handler.stop()
                print("✓ All devices stopped!")
            else:
                print("No devices to stop.")
        
        elif choice == '5':
            print("\nExiting...")
            if device_handler:
                device_handler.stop()
            print("Goodbye!")
            break
        
        else:
            print("Invalid option!")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nApplication stopped by user.")
