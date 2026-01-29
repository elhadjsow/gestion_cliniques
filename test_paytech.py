#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_clinique.settings')
django.setup()

import requests
from django.conf import settings
import json

# Test de la requête Paytech
payload = {
    "item_name": "Test Facture 1",
    "item_price": "200",
    "currency": "XOF",
    "command_name": "Test Paiement",
    "ref_command": "TEST-001",
    "return_url": "http://127.0.0.1:8000/factures/1/confirmation/",
    "cancel_url": "http://127.0.0.1:8000/factures/1/annulation/",
    "notification_url": "http://127.0.0.1:8000/ipn/",
    "env": "test",
    "api_key": settings.PAYTECH_API_KEY,
    "buyer_email": "test@example.com",
    "buyer_phone": "770000000",
    "description": "Test de paiement",
}

print("\n" + "="*60)
print("[TEST PAYTECH] Configuration")
print("="*60)
print(f"API_KEY: {settings.PAYTECH_API_KEY[:10]}...{settings.PAYTECH_API_KEY[-10:]}")
print(f"SECRET_KEY: {settings.PAYTECH_SECRET_KEY[:10]}...{settings.PAYTECH_SECRET_KEY[-10:]}")

print("\n" + "="*60)
print("[TEST PAYTECH] Payload envoyé")
print("="*60)
print(json.dumps(payload, indent=2))

print("\n" + "="*60)
print("[TEST PAYTECH] Envoi de la requête...")
print("="*60)

try:
    import urllib.parse
    
    # Tentative 1 : Essayer avec JSON
    print("\n[TEST] Tentative 1 : Format JSON...")
    response = requests.post(
        "https://paytech.sn/api/payment/request-payment",
        json=payload,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json"
        },
        timeout=15
    )
    
    print(f"✓ Status HTTP (JSON): {response.status_code}")
    print(f"✓ Réponse:\n{response.text[:500]}\n")
    
    # Si erreur 401, essayer avec form-urlencoded
    if response.status_code == 401:
        print("\n[TEST] Tentative 2 : Format form-urlencoded...")
        response = requests.post(
            "https://paytech.sn/api/payment/request-payment",
            data=urllib.parse.urlencode(payload),
            headers={
                "Content-Type": "application/x-www-form-urlencoded",
                "Accept": "application/json"
            },
            timeout=15
        )
        print(f"✓ Status HTTP (form): {response.status_code}")
        print(f"✓ Réponse:\n{response.text[:500]}\n")
    
    print(f"✓ Status HTTP: {response.status_code}")
    print(f"✓ Headers: {dict(response.headers)}")
    print(f"✓ Réponse brute:\n{response.text}\n")
    
    if response.status_code == 200:
        try:
            data = response.json()
            print("✓ JSON parsé avec succès:")
            print(json.dumps(data, indent=2))
            
            if "success" in data and data["success"]:
                print(f"\n✓✓ SUCCÈS! URL de redirection: {data.get('redirect_url')}")
            else:
                print(f"\n✗ Erreur: {data.get('message', 'Erreur inconnue')}")
        except json.JSONDecodeError:
            print("✗ Erreur: Réponse n'est pas du JSON")
    else:
        print(f"✗ Erreur HTTP {response.status_code}")
        
except requests.exceptions.Timeout:
    print("✗ Erreur: Délai d'attente dépassé (timeout)")
except requests.exceptions.ConnectionError as e:
    print(f"✗ Erreur: Impossible de se connecter à Paytech")
    print(f"   {e}")
except Exception as e:
    print(f"✗ Erreur générale: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "="*60)
