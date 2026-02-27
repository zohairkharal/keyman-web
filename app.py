from flask import Flask, render_template, request, jsonify, redirect, url_for
from pathlib import Path
import webbrowser
import threading
import os

from encryption import KeyEncryption
from models import db, APIKey, ProviderConfig

def create_app():
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = os.urandom(24)
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{Path.home()}/.config/keyman-web/keys.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize extensions
    db.init_app(app)
    encryption = KeyEncryption()
    
    with app.app_context():
        db.create_all()
    
    @app.route('/')
    def index():
        keys = APIKey.query.order_by(APIKey.provider_name).all()
        providers_by_category = ProviderConfig.get_providers_by_category()
        return render_template('index.html', keys=keys, providers_by_category=providers_by_category)
    
    @app.route('/api/keys', methods=['GET'])
    def get_keys():
        keys = APIKey.query.order_by(APIKey.provider_name).all()
        return jsonify([key.to_dict() for key in keys])
    
    @app.route('/api/keys', methods=['POST'])
    def add_key():
        data = request.json
        provider_id = data.get('provider')
        api_key = data.get('api_key')
        notes = data.get('notes', '')
        
        # Custom provider fields
        custom_name = data.get('custom_name', '')
        custom_env_var = data.get('custom_env_var', '')
        
        if not provider_id or not api_key:
            return jsonify({'error': 'Provider and API key are required'}), 400
        
        provider_config = ProviderConfig.get_provider(provider_id)
        if not provider_config:
            return jsonify({'error': 'Invalid provider'}), 400
        
        # Handle custom provider
        is_custom = provider_config.get('customizable', False)
        if is_custom:
            if not custom_name or not custom_env_var:
                return jsonify({'error': 'Custom service name and environment variable name are required'}), 400
            provider_name = custom_name
            env_variable = custom_env_var
            # Use a unique provider id for custom entries
            provider_id = f"custom_{custom_name.lower().replace(' ', '_')}"
        else:
            provider_name = provider_config['name']
            env_variable = provider_config['env_var']
        
        # Check if key already exists for this provider
        existing = APIKey.query.filter_by(provider=provider_id).first()
        if existing:
            return jsonify({'error': f'Key for {provider_name} already exists. Delete it first.'}), 409
        
        # Encrypt and save
        encrypted = encryption.encrypt(api_key)
        masked = APIKey.mask_key(api_key)
        
        new_key = APIKey(
            provider=provider_id,
            provider_name=provider_name,
            encrypted_key=encrypted,
            masked_key=masked,
            env_variable=env_variable,
            notes=notes,
        )
        
        db.session.add(new_key)
        db.session.commit()
        
        return jsonify(new_key.to_dict()), 201
    
    @app.route('/api/keys/<int:key_id>', methods=['DELETE'])
    def delete_key(key_id):
        key = APIKey.query.get_or_404(key_id)
        db.session.delete(key)
        db.session.commit()
        return jsonify({'message': 'Key deleted'}), 200
    
    @app.route('/api/keys/<int:key_id>/reveal', methods=['POST'])
    def reveal_key(key_id):
        key = APIKey.query.get_or_404(key_id)
        decrypted = encryption.decrypt(key.encrypted_key)
        return jsonify({'api_key': decrypted})
    
    @app.route('/api/keys/<int:key_id>/copy', methods=['POST'])
    def copy_key(key_id):
        key = APIKey.query.get_or_404(key_id)
        decrypted = encryption.decrypt(key.encrypted_key)
        
        # Copy to clipboard using pbcopy (macOS)
        import subprocess
        subprocess.run(['pbcopy'], input=decrypted.encode())
        
        return jsonify({'message': 'Key copied to clipboard'})
    
    @app.route('/api/export', methods=['GET'])
    def export_keys():
        keys = APIKey.query.all()
        export_data = []
        
        for key in keys:
            decrypted = encryption.decrypt(key.encrypted_key)
            export_data.append(f'export {key.env_variable}="{decrypted}"')
        
        export_text = '\n'.join(export_data)
        
        # Copy to clipboard
        import subprocess
        subprocess.run(['pbcopy'], input=export_text.encode())
        
        return jsonify({
            'message': 'Environment variables copied to clipboard',
            'count': len(keys),
            'preview': export_text[:200] + '...' if len(export_text) > 200 else export_text
        })
    
    @app.route('/api/providers', methods=['GET'])
    def get_providers():
        return jsonify(ProviderConfig.get_provider_list())
    
    return app

if __name__ == '__main__':
    app = create_app()
    
    # Open browser automatically
    def open_browser():
        webbrowser.open('http://127.0.0.1:5050/')
    
    threading.Timer(1.5, open_browser).start()
    
    print("=" * 50)
    print("KeyMan Web - AI API Key Manager")
    print("=" * 50)
    print("Starting server at: http://127.0.0.1:5050/")
    print("Press Ctrl+C to stop")
    print("=" * 50)
    
    app.run(debug=False, port=5050)
