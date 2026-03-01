#!/usr/bin/env python
"""
Test script for OceanSphere AI platform
Run this to verify all endpoints are working correctly
"""

import requests
import json
import time

BASE_URL = "http://127.0.0.1:8000"

def test_health():
    """Test health check endpoint"""
    print("\n🔍 Testing Health Check...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"✅ Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_simulate():
    """Test ecosystem simulation"""
    print("\n🔍 Testing Ecosystem Simulation...")
    payload = {
        "temperature": 22,
        "fishing_pressure": 6,
        "pollution": 2
    }
    try:
        response = requests.post(f"{BASE_URL}/simulate", json=payload)
        print(f"✅ Status: {response.status_code}")
        result = response.json()
        print(f"   Plankton: {result['plankton_biomass']:.1f}")
        print(f"   Fish Population: {result['fish_population']:.1f}")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_causal():
    """Test causal analysis"""
    print("\n🔍 Testing Causal Analysis...")
    payload = {
        "temperature": 24,
        "fishing_pressure": 7,
        "pollution": 3
    }
    try:
        response = requests.post(f"{BASE_URL}/causal", json=payload)
        print(f"✅ Status: {response.status_code}")
        result = response.json()
        print(f"   Detected {len(result['causal_chains'])} causal effects:")
        for chain in result['causal_chains'][:2]:
            print(f"   - {chain}")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_risk():
    """Test risk scoring"""
    print("\n🔍 Testing Risk Scoring (MBSI)...")
    payload = {
        "temperature": 22,
        "fishing_pressure": 6,
        "pollution": 2,
        "species_diversity": 70
    }
    try:
        response = requests.post(f"{BASE_URL}/risk", json=payload)
        print(f"✅ Status: {response.status_code}")
        result = response.json()
        print(f"   MBSI Score: {result['mbsi']:.1f} / 100")
        print(f"   Risk Level: {result['risk_level']}")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_rag():
    """Test RAG explanation"""
    print("\n🔍 Testing RAG Explanation Layer...")
    payload = {
        "question": "Why is biodiversity declining?"
    }
    try:
        response = requests.post(f"{BASE_URL}/explain", json=payload)
        print(f"✅ Status: {response.status_code}")
        result = response.json()
        print(f"   Answer: {result['answer'][:100]}...")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def run_all_tests():
    """Run all tests"""
    print("=" * 60)
    print("🌊 OceanSphere AI - Platform Health Check")
    print("=" * 60)
    
    # Check if server is running
    try:
        requests.get(f"{BASE_URL}/health", timeout=2)
    except:
        print("\n❌ ERROR: Backend server is not running!")
        print("   Start it with: uvicorn main:app --reload")
        return False
    
    tests = [
        test_health,
        test_simulate,
        test_causal,
        test_risk,
        test_rag
    ]
    
    results = []
    for test in tests:
        results.append(test())
        time.sleep(0.5)  # Small delay between requests
    
    print("\n" + "=" * 60)
    print(f"Tests Passed: {sum(results)}/{len(results)}")
    print("=" * 60)
    
    if all(results):
        print("\n✅ All systems operational! Frontend ready at http://localhost:8501")
        return True
    else:
        print("\n⚠️  Some tests failed. Check the errors above.")
        return False

if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
