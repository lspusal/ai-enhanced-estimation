#!/usr/bin/env python3
"""
Test examples for AI-Enhanced Software Effort Estimation API

Run these tests to validate the API functionality.
Make sure the API server is running (python app.py) before executing.
"""

import requests
import json

API_BASE_URL = "http://localhost:5001"

def test_ucp_ai_endpoint():
    """Test UCP-AI methodology endpoint with complete factors."""
    print("Testing UCP-AI endpoint...")
    
    data = {
        "uucw": 100,
        "uaw": 20,
        "traditional_technical_factors": {
            "t1_distributed_system": 4,
            "t2_response_time": 3,
            "t3_end_user_efficiency": 4,
            "t4_complex_processing": 3,
            "t5_reusable_code": 4,
            "t6_easy_install": 2,
            "t7_easy_use": 5,
            "t8_portability": 3,
            "t9_easy_change": 4,
            "t10_concurrent_use": 4,
            "t11_security_features": 5,
            "t12_third_party": 3,
            "t13_training_needs": 2
        },
        "traditional_environmental_factors": {
            "e1_familiar_methodology": 4,
            "e2_application_experience": 3,
            "e3_paradigm_experience": 4,
            "e4_lead_analyst_capability": 4,
            "e5_motivation": 5,
            "e6_stable_requirements": 3,
            "e7_part_time_workers": 1,
            "e8_difficult_language": 2
        },
        "ai_technical_factors": {
            "t14_llm_integration": 3,
            "t15_ai_agent_complexity": 2,
            "t16_prompt_engineering": 4,
            "t17_ai_data_processing": 3,
            "t18_ai_model_management": 2
        },
        "ai_environmental_factors": {
            "e9_ai_team_experience": 2,
            "e10_ai_infrastructure": 4,
            "e11_ai_compliance_requirements": 3
        },
        "integration_level": 2
    }
    
    try:
        response = requests.post(f"{API_BASE_URL}/api/estimate/ucp-ai", json=data, timeout=30)
        result = response.json()
        
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(result, indent=2)}")
        
        if result.get('success'):
            effort = result['results']['estimated_effort']
            print(f"[SUCCESS] UCP-AI Estimated Effort: {effort} person-hours")
        else:
            print(f"[ERROR] {result.get('error')}")
            
    except Exception as e:
        print(f"[ERROR] Request failed: {str(e)}")
    
    print("-" * 50)

def test_cocomo_ai_endpoint():
    """Test COCOMO-AI methodology endpoint with complete factors."""
    print("Testing COCOMO-AI endpoint...")
    
    data = {
        "size_kloc": 50,
        "traditional_effort_multipliers": {
            "rely": 1.15,
            "data": 1.08,
            "cplx": 1.17,
            "ruse": 1.07,
            "docu": 1.11,
            "time": 1.11,
            "stor": 1.05,
            "pvol": 1.04,
            "acap": 0.85,
            "pcap": 0.88,
            "pcon": 0.90,
            "apex": 0.95,
            "plex": 0.91,
            "ltex": 0.91,
            "tool": 0.90
        },
        "ai_effort_multipliers": {
            "rely_ai": 1.15,
            "cplx_ai": 1.34,
            "aiex_ai": 0.95,
            "aica_ai": 0.90,
            "airf_ai": 1.10
        },
        "traditional_scale_factors": {
            "prec": 3,
            "flex": 4,
            "resl": 3,
            "team": 4,
            "pmat": 3
        },
        "ai_scale_factors": {
            "prec_ai": 3,
            "flex_ai": 3,
            "team_ai": 4
        },
        "integration_level": 3
    }

def test_fp_ai_endpoint():
    """Test FP-AI methodology endpoint with complete factors."""
    print("Testing FP-AI endpoint...")
    
    data = {
        "traditional_functional_components": {
            "external_inputs": {"simple": 5, "average": 8, "complex": 3},
            "external_outputs": {"simple": 3, "average": 7, "complex": 5},
            "external_inquiries": {"simple": 8, "average": 4, "complex": 2},
            "internal_files": {"simple": 2, "average": 6, "complex": 4},
            "external_interfaces": {"simple": 3, "average": 4, "complex": 2}
        },
        "ai_functional_components": {
            "ai_external_interface": {"simple": 2, "average": 4, "complex": 6},
            "ai_processing_function": {"simple": 1, "average": 5, "complex": 8},
            "ai_data_store": {"simple": 2, "average": 3, "complex": 4},
            "ai_model_management": {"simple": 1, "average": 2, "complex": 3}
        },
        "traditional_gsc_factors": {
            "data_communications": 4,
            "distributed_processing": 5,
            "performance": 4,
            "heavily_used_config": 3,
            "transaction_rate": 4,
            "online_data_entry": 5,
            "end_user_efficiency": 5,
            "online_update": 4,
            "complex_processing": 4,
            "reusability": 4,
            "installation_ease": 3,
            "operational_ease": 4,
            "multiple_sites": 3,
            "facilitate_change": 5
        },
        "ai_complexity_factors": {
            "ai_model_complexity": 4,
            "ai_data_complexity": 5,
            "ai_integration_complexity": 4,
            "ai_performance_requirements": 5,
            "ai_interpretability": 3
        },
        "integration_level": 3
    }
    
    try:
        response = requests.post(f"{API_BASE_URL}/api/estimate/fp-ai", json=data, timeout=30)
        result = response.json()
        
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print(f"Estimated effort: {result['estimated_effort']} function points")
            print("FP-AI endpoint: PASSED")
            return True
        else:
            print(f"Error: {result}")
            print("FP-AI endpoint: FAILED")
            return False
            
    except Exception as e:
        print(f"FP-AI endpoint: FAILED - {str(e)}")
        return False

def test_health_check():
    """Test API health check."""
    print("Testing API health check...")
    
    try:
        response = requests.get(f"{API_BASE_URL}/", timeout=30)
        result = response.json()
        
        print(f"Status: {response.status_code}")
        print(f"API Status: {result.get('status')}")
        print(f"Available Methods: {result.get('methods')}")
        
    except Exception as e:
        print(f"[ERROR] Health check failed: {str(e)}")
    
    print("-" * 50)

if __name__ == "__main__":
    print("AI-Enhanced Software Effort Estimation API - Test Suite")
    print("=" * 60)
    
    # Test all endpoints
    test_health_check()
    test_ucp_ai_endpoint()
    test_cocomo_ai_endpoint()
    test_fp_ai_endpoint()
    
    print("Testing completed!")
    print("\nNext steps:")
    print("1. Review the estimation results")
    print("2. Adjust parameters based on your project characteristics")
    print("3. Integrate with your project management tools")