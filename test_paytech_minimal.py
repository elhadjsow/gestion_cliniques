#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_clinique.settings')
django.setup()

import requests
from django.conf import settings
import json
import urllib.parse

print("\n" + "="*70)
print("[TEST PAYTECH MINIMAL] Test avec payload minimal")
print("="*70)

# Essayer avec EXACTEMENT ce que la documentation Paytech demande
payloads = [
    # Payload 1: Minimal selon documentation
    {
        "item_name": "Test",
        "item_price": "100",
        "currency": "XOF",
        "ref_command": "TEST-001",
        "command_name": "Test",
        "api_key": settings.PAYTECH_API_KEY,
    },
    # Payload 2: Avec tous les champs
    {
        "item_name": "Test",
        "item_price": "100",
        "currency": "XOF",
        "ref_command": "TEST-002",
        "command_name": "Test",
        "api_key": settings.PAYTECH_API_KEY,
        "return_url": "http://localhost:8000/confirmation/",
        "cancel_url": "http://localhost:8000/annulation/",
        "notification_url": "http://localhost:8000/ipn/",
        "env": "test",
    },
]

for i, payload in enumerate(payloads, 1):
    print(f"\n[PAYLOAD {i}]")
    print(json.dumps(payload, indent=2))
    
    # Test JSON
    print("\n→ Essai format JSON...")
    try:
        response = requests.post(
            "https://paytech.sn/api/payment/request-payment",
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=5
        )
        print(f"  Status: {response.status_code}")
        print(f"  Réponse: {response.text[:300]}")
    except Exception as e:
        print(f"  ✗ Erreur: {e}")
    
    # Test form-urlencoded
    print("\n→ Essai format form-urlencoded...")
    try:
        response = requests.post(
            "https://paytech.sn/api/payment/request-payment",
            data=urllib.parse.urlencode(payload),
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            timeout=5
        )
        print(f"  Status: {response.status_code}")
        print(f"  Réponse: {response.text[:300]}")
    except Exception as e:
        print(f"  ✗ Erreur: {e}")

print("\n" + "="*70 + "\n")
