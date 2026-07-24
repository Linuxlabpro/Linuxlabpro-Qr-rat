#!/usr/bin/env python3
"""
Android Device Client
Runs on target Android device (via Termux or similar)
Connects to server via QR code
"""

import os
import json
import socket
import threading
import subprocess
import time
import base64
from pathlib import Path

class AndroidClient:
    """Android device client"""
    
    def __init__(self, qr_data):
        self.device_id = qr_data.get('device_id')
        self.auth_token = qr_data.get('token')
        self.server_info = qr_data.get('server')
        self.socket = None
        self.connected = False
        self.command_thread = None
        
    def connect_to_server(self):
        """Connect to remote server"""
        try:
            host, port = self.server_info.split(':')
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.connect((host, int(port)))
            self.connected = True
            print(f"✓ Connected to server: {host}:{port}")
            return True
        except Exception as e:
            print(f"Connection error: {e}")
            return False
    
    def take_screenshot(self):
        """Take device screenshot"""
        try:
            # Using screencap for Android
            subprocess.run(['screencap', '-p', '/sdcard/screen.png'], check=True)
            
            with open('/sdcard/screen.png', 'rb') as f:
                image_data = f.read()
            
            return image_data
        except Exception as e:
            print(f"Screenshot error: {e}")
            return None
    
    def execute_click(self, x, y):
        """Simulate touch click"""
        try:
            subprocess.run(['input', 'tap', str(x), str(y)], check=True)
        except Exception as e:
            print(f"Click error: {e}")
    
    def execute_type(self, text):
        """Type text"""
        try:
            subprocess.run(['input', 'text', text], check=True)
        except Exception as e:
            print(f"Type error: {e}")
    
    def execute_swipe(self, from_coords, to_coords):
        """Perform swipe gesture"""
        try:
            x1, y1 = from_coords
            x2, y2 = to_coords
            subprocess.run(['input', 'swipe', str(x1), str(y1), str(x2), str(y2)], check=True)
        except Exception as e:
            print(f"Swipe error: {e}")
    
    def open_app(self, app_name):
        """Open application"""
        app_packages = {
            'instagram': 'com.instagram.android',
            'whatsapp': 'com.whatsapp',
            'contacts': 'com.android.contacts',
            'messages': 'com.android.messaging',
            'chrome': 'com.android.chrome',
            'settings': 'com.android.settings'
        }
        
        try:
            package = app_packages.get(app_name.lower())
            if package:
                subprocess.run(['am', 'start', '-n', f'{package}/.MainActivity'], check=True)
            else:
                print(f"Unknown app: {app_name}")
        except Exception as e:
            print(f"App open error: {e}")
    
    def handle_command(self, command):
        """Process incoming command"""
        try:
            action = command.get('action')
            
            if action == 'screenshot':
                screenshot = self.take_screenshot()
                self.socket.send(screenshot)
            
            elif action == 'click':
                self.execute_click(command.get('x'), command.get('y'))
            
            elif action == 'type':
                self.execute_type(command.get('text'))
            
            elif action == 'swipe':
                from_coords = command.get('from')
                to_coords = command.get('to')
                self.execute_swipe(from_coords, to_coords)
            
            elif action == 'open_app':
                self.open_app(command.get('app'))
            
            else:
                print(f"Unknown action: {action}")
        
        except Exception as e:
            print(f"Command execution error: {e}")
    
    def command_listener(self):
        """Listen for commands from server"""
        while self.connected:
            try:
                data = self.socket.recv(4096)
                if not data:
                    break
                
                command = json.loads(data.decode())
                self.handle_command(command)
            
            except Exception as e:
                print(f"Listener error: {e}")
                break
        
        self.connected = False
    
    def start(self):
        """Start client"""
        if self.connect_to_server():
            # Start command listener thread
            self.command_thread = threading.Thread(target=self.command_listener, daemon=True)
            self.command_thread.start()
            
            print(f"Device {self.device_id} connected and listening...")
            
            # Keep running
            try:
                while self.connected:
                    time.sleep(1)
            except KeyboardInterrupt:
                print("\nClient stopped.")
                self.connected = False
        else:
            print("Failed to connect to server")

def main():
    """Main client entry point"""
    print("\nAndroid Device Client Starting...")
    
    # QR data would come from scanning QR code
    # For demo, using sample data
    qr_data = {
        'device_id': 'abc12345',
        'token': 'xyz789token',
        'server': '192.168.1.1:5000'
    }
    
    client = AndroidClient(qr_data)
    client.start()

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\nApplication stopped.")
