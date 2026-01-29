import requests
import stripe
from django.conf import settings
from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Facture
from consultations.models import Consultation
from django.contrib.auth.decorators import login_required
from utilisateurs.views import role_required
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages

# Configuration de Stripe
stripe.api_key = settings.STRIPE_SECRET_KEY

@login_required
@role_required(["admin", "secretaire"])
def liste_factures(request):
    factures = Facture.objects.select_related('consultation').all()
    return render(request, 'factures/liste.html', {'factures': factures})

@login_required
@role_required(["admin", "secretaire"])
def ajouter_facture(request):
    consultations = Consultation.objects.all()
    if request.method == 'POST':
        consultation_id = request.POST.get('consultation')
        montant = request.POST.get('montant')
        if not consultation_id or not montant:
            messages.error(request, "Veuillez remplir tous les champs.")
        else:
            try:
                consultation = Consultation.objects.get(id=consultation_id)
                Facture.objects.create(consultation=consultation, montant=montant)
                messages.success(request, "Facture créée avec succès.")
                return redirect('factures:liste_factures')
            except Consultation.DoesNotExist:
                messages.error(request, "Consultation invalide.")
    return render(request, 'factures/ajouter.html', {'consultations': consultations})

@login_required
@role_required(["admin", "secretaire"])
def payer_facture(request, facture_id):
    facture = Facture.objects.get(id=facture_id)
    if request.method == 'POST':
        consultation = facture.consultation
        patient = consultation.patient.utilisateur
        import json
        import urllib.parse

        payload = {
            "item_name": f"Facture {facture.id}",
            "item_price": str(int(float(facture.montant))),
            "currency": "XOF",
            "command_name": f"Paiement facture {facture.id}",
            "ref_command": f"FACTURE-{facture.id}",
            "return_url": request.build_absolute_uri(f"/factures/{facture.id}/confirmation/"),
            "cancel_url": request.build_absolute_uri(f"/factures/{facture.id}/annulation/"),
            "notification_url": request.build_absolute_uri("/factures/ipn/"),
            "env": "test",
            "api_key": settings.PAYTECH_API_KEY,
            "buyer_email": patient.email or "test@example.com",
            "buyer_phone": (patient.telephone or "770000000").replace(" ", "").replace("+", "00"),
            "description": f"Paiement facture #{facture.id}",
        }

        try:
            print(f"\n[PAYTECH] ========== REQUÊTE PAYTECH ==========")
            print(f"[PAYTECH] Montant: {facture.montant} FCFA")
            print(f"[PAYTECH] Patient: {patient.get_full_name()}")
            print(f"[PAYTECH] Mode test: {settings.PAYTECH_TEST_MODE}")
            print(f"[PAYTECH] Payload: {json.dumps(payload, indent=2)}")
            print(f"[PAYTECH] ========================================\n")
            
            # MODE TEST: Simuler Paytech
            if getattr(settings, 'PAYTECH_TEST_MODE', False):
                print(f"[PAYTECH] 🧪 MODE TEST ACTIVÉ\n")
                facture.reference_paytech = f"TEST-TOKEN-{facture.id}"
                facture.payee = True
                facture.save()
                # Rediriger vers la page de redirection simulée
                return render(request, 'factures/paytech_redirect.html', {
                    'facture': facture,
                    'reference': f"TEST-TOKEN-{facture.id}"
                })
            
            # MODE RÉEL: Appeler Paytech
            response = requests.post(
                "https://paytech.sn/api/payment/request-payment",
                data=urllib.parse.urlencode(payload),
                headers={"Content-Type": "application/x-www-form-urlencoded"},
                timeout=5
            )
            
            print(f"[PAYTECH] Status: {response.status_code}")
            print(f"[PAYTECH] Réponse: {response.text[:300]}\n")
            
            if response.status_code == 200:
                try:
                    data = response.json()
                    if data.get("success"):
                        facture.reference_paytech = data.get("token")
                        facture.save()
                        return redirect(data.get("redirect_url"))
                    else:
                        messages.error(request, f"Erreur: {data.get('message')}")
                except:
                    messages.error(request, "Erreur de réponse Paytech")
            else:
                try:
                    data = response.json()
                    messages.error(request, f"Erreur Paytech: {data.get('message')}")
                except:
                    messages.error(request, f"Erreur HTTP {response.status_code}")
                    
        except Exception as e:
            print(f"[PAYTECH] Erreur: {e}")
            messages.error(request, f"Erreur: {str(e)}")
            
    return render(request, 'factures/payer_simple.html', {'facture': facture})

@csrf_exempt
def ipn_paytech(request):
    """Gère les notifications instantanées de paiement (IPN) de Paytech"""
    print(f"\n[PAYTECH-IPN] ========== CALLBACK REÇU ==========")
    print(f"[PAYTECH-IPN] Méthode: {request.method}")
    print(f"[PAYTECH-IPN] POST data: {request.POST}")
    print(f"[PAYTECH-IPN] GET data: {request.GET}")
    
    try:
        if request.method == 'POST':
            # Récupérer les paramètres
            status = request.POST.get('status')
            reference = request.POST.get('reference')
            ref_command = request.POST.get('ref_command')
            
            print(f"[PAYTECH-IPN] Status: {status}")
            print(f"[PAYTECH-IPN] Reference: {reference}")
            print(f"[PAYTECH-IPN] Ref_command: {ref_command}")
            
            # Extraire l'ID de la facture depuis ref_command (ex: FACTURE-1)
            if ref_command and ref_command.startswith('FACTURE-'):
                try:
                    facture_id = int(ref_command.split('-')[1])
                    facture = Facture.objects.get(id=facture_id)
                    
                    if status == 'success' or status == '1':
                        facture.payee = True
                        facture.reference_paytech = reference
                        facture.save()
                        print(f"[PAYTECH-IPN] ✓ Facture {facture_id} marquée comme payée")
                    
                    print(f"[PAYTECH-IPN] ========================================\n")
                    return JsonResponse({"status": "ok"}, status=200)
                except (ValueError, Facture.DoesNotExist) as e:
                    print(f"[PAYTECH-IPN] ✗ Erreur: {e}")
        
        print(f"[PAYTECH-IPN] ========================================\n")
        return JsonResponse({"status": "ok"}, status=200)
        
    except Exception as e:
        print(f"[PAYTECH-IPN] ✗ Erreur générale: {e}")
        import traceback
        traceback.print_exc()
        return JsonResponse({"error": str(e)}, status=400)

@csrf_exempt
def confirmation_paytech(request, facture_id):
    facture = Facture.objects.get(id=facture_id)
    if request.method == 'POST':
        # Exemple de traitement du retour Paytech
        status = request.POST.get('status')
        reference = request.POST.get('reference')
        print(f"Callback Paytech reçu : status={status}, reference={reference}")  # Log pour suivi
        if status == 'success':
            facture.payee = True
            if reference:
                facture.reference_paytech = reference
            facture.save()
            message = "Paiement confirmé avec succès."
        else:
            message = "Paiement non confirmé."
        return render(request, 'factures/confirmation.html', {'facture': facture, 'message': message})
    return render(request, 'factures/confirmation.html', {'facture': facture, 'message': None})

@csrf_exempt
def annulation_paytech(request, facture_id):
    """Gère l'annulation de paiement via Paytech"""
    facture = Facture.objects.get(id=facture_id)
    messages.warning(request, "Le paiement a été annulé.")
    return render(request, 'factures/payer_simple.html', {'facture': facture})


@login_required
@role_required(["admin", "secretaire"])
def payer_stripe(request, facture_id):
    """Gère le paiement via Stripe"""
    facture = Facture.objects.get(id=facture_id)
    
    if request.method == 'POST':
        try:
            print(f"\n[STRIPE] ========== SESSION DE PAIEMENT ==========")
            print(f"[STRIPE] Facture ID: {facture_id}")
            print(f"[STRIPE] Montant XOF: {facture.montant}")
            
            # Créer une session de paiement Stripe
            # Convertir le montant XOF en USD (approximativement 1 USD = 600 XOF)
            # Stripe minimum: 50 cents
            montant_usd = max(50, int(float(facture.montant) / 600 * 100))  # Montant en cents USD (minimum 50¢)
            
            print(f"[STRIPE] Montant USD (cents): {montant_usd}")
            print(f"[STRIPE] Clé API configurée: {bool(stripe.api_key)}")
            
            session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=[{
                    'price_data': {
                        'currency': 'usd',
                        'product_data': {
                            'name': f'Facture #{facture.id}',
                            'description': f'Paiement facture {facture.consultation.patient.utilisateur.get_full_name()}',
                        },
                        'unit_amount': montant_usd,
                    },
                    'quantity': 1,
                }],
                mode='payment',
                success_url=request.build_absolute_uri(f'/factures/{facture.id}/stripe-success/'),
                cancel_url=request.build_absolute_uri(f'/factures/{facture.id}/stripe-cancel/'),
                customer_email=facture.consultation.patient.utilisateur.email,
            )
            
            print(f"[STRIPE] Session créée: {session.id}")
            print(f"[STRIPE] URL de redirection: {session.url}")
            print(f"[STRIPE] =========================================\n")
            
            facture.reference_paytech = session.id
            facture.save()
            
            return redirect(session.url)
            
        except Exception as e:
            print(f"[STRIPE] ✗ ERREUR: {str(e)}")
            import traceback
            traceback.print_exc()
            messages.error(request, f"Erreur Stripe: {str(e)}")
            return render(request, 'factures/payer_simple.html', {'facture': facture})
    
    return render(request, 'factures/payer_simple.html', {'facture': facture})


@csrf_exempt
def stripe_success(request, facture_id):
    """Succès du paiement Stripe"""
    facture = Facture.objects.get(id=facture_id)
    facture.payee = True
    facture.save()
    messages.success(request, "Paiement réussi via Stripe!")
    return render(request, 'factures/confirmation.html', {'facture': facture, 'message': 'Paiement confirmé via Stripe'})


@csrf_exempt
def stripe_cancel(request, facture_id):
    """Annulation du paiement Stripe"""
    facture = Facture.objects.get(id=facture_id)
    messages.warning(request, "Paiement Stripe annulé.")
    return render(request, 'factures/payer_simple.html', {'facture': facture})

