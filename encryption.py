from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64
import os
import subprocess
from pathlib import Path

class KeyEncryption:
    def __init__(self):
        self.config_dir = Path.home() / '.config' / 'keyman-web'
        self.config_dir.mkdir(parents=True, exist_ok=True)
        self.salt_file = self.config_dir / 'salt'
        self._init_salt()
    
    def _init_salt(self):
        if not self.salt_file.exists():
            salt = os.urandom(16)
            self.salt_file.write_bytes(salt)
    
    def _get_machine_id(self):
        try:
            result = subprocess.run(
                ['ioreg', '-rd1', '-c', 'IOPlatformExpertDevice'],
                capture_output=True, text=True
            )
            for line in result.stdout.split('\n'):
                if 'IOPlatformUUID' in line:
                    return line.split('"')[-2]
        except:
            pass
        # Fallback to a static secret
        return "keyman-web-secret-key"
    
    def _get_key(self):
        salt = self.salt_file.read_bytes()
        machine_id = self._get_machine_id().encode()
        
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=480000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(machine_id))
        return key
    
    def encrypt(self, data: str) -> str:
        f = Fernet(self._get_key())
        return f.encrypt(data.encode()).decode()
    
    def decrypt(self, token: str) -> str:
        f = Fernet(self._get_key())
        return f.decrypt(token.encode()).decode()
