#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_clinique.settings')
django.setup()

import requests
from django.conf import settings
import json
import urllib.parse

API_KEY = settings.PAYTECH_API_KEY

print("\n" + "="*80)
print("TEST PAYTECH - Analyse du problème 401")
print("="*80)
print(f"Clé API: {API_KEY[:30]}...")

# Test 1: Payload MINIMAL
print("\n[TEST 1] Payload MINIMAL (juste les champs obligatoires)")
print("-" * 80)
payload1 = {
    "item_name": "Test",
    "item_price": "100",
    "currency": "XOF",
    "command_name": "Test",
    "api_key": API_KEY,
}
print(json.dumps(payload1, indent=2))

response = requests.post(
    "https://paytech.sn/api/payment/request-payment",
    json=payload1,
    timeout=5
)
print(f"Status: {response.status_code}")
print(f"Réponse: {response.text}\n")

# Test 2: Sans item_price (essayer avec le montant)
print("\n[TEST 2] Avec ref_command")
print("-" * 80)
payload2 = {
    "item_name": "Facture Test",
    "item_price": "100",
    "currency": "XOF",
    "command_name": "Paiement",
    "ref_command": "FAC-001",
    "api_key": API_KEY,
}
print(json.dumps(payload2, indent=2))

response = requests.post(
    "https://paytech.sn/api/payment/request-payment",
    json=payload2,
    timeout=5
)
print(f"Status: {response.status_code}")
print(f"Réponse: {response.text}\n")

# Test 3: Format URL-encoded
print("\n[TEST 3] Format form-urlencoded (au lieu de JSON)")
print("-" * 80)
payload3 = {
    "item_name": "Test",
    "item_price": "100",
    "currency": "XOF",
    "command_name": "Test",
    "ref_command": "TEST-001",
    "api_key": API_KEY,
}
print(json.dumps(payload3, indent=2))

response = requests.post(
    "https://paytech.sn/api/payment/request-payment",
    data=urllib.parse.urlencode(payload3),
    headers={"Content-Type": "application/x-www-form-urlencoded"},
    timeout=5
)
print(f"Status: {response.status_code}")
print(f"Réponse: {response.text}\n")

# Test 4: Avec tous les URLs
print("\n[TEST 4] Payload COMPLET avec toutes les URLs")
print("-" * 80)
payload4 = {
    "item_name": "Facture Test",
    "item_price": "100",
    "currency": "XOF",
    "command_name": "Paiement de facture",
    "ref_command": "FAC-001",
    "return_url": "http://localhost:8000/factures/1/confirmation/",
    "cancel_url": "http://localhost:8000/factures/1/annulation/",
    "notification_url": "http://localhost:8000/factures/ipn/",
    "env": "test",
    "api_key": API_KEY,
}
print(json.dumps(payload4, indent=2))

response = requests.post(
    "https://paytech.sn/api/payment/request-payment",
    data=urllib.parse.urlencode(payload4),
    headers={"Content-Type": "application/x-www-form-urlencoded"},
    timeout=5
)
print(f"Status: {response.status_code}")
print(f"Réponse: {response.text}\n")

print("="*80)
print("FIN DES TESTS")
print("="*80 + "\n")
