"""
Python client examples for AI-Enhanced Software Effort Estimation API
"""

import requests
import json

class AIEstimationClient:
    """Simple client for the AI estimation API."""
    
    def __init__(self, base_url="http://localhost:5000"):
        self.base_url = base_url
    
    def estimate_ucp_ai(self, uucw, uaw, ai_technical_factors, ai_environmental_factors, integration_level):
        """Get UCP-AI estimation."""
        data = {
            "uucw": uucw,
            "uaw": uaw,
            "ai_technical_factors": ai_technical_factors,
            "ai_environmental_factors": ai_environmental_factors,
            "integration_level": integration_level
        }
        
        response = requests.post(f"{self.base_url}/api/estimate/ucp-ai", json=data)
        return response.json()
    
    def estimate_cocomo_ai(self, size_kloc, ai_effort_multipliers, ai_scale_factors, integration_level):
        """Get COCOMO-AI estimation."""
        data = {
            "size_kloc": size_kloc,
            "ai_effort_multipliers": ai_effort_multipliers,
            "ai_scale_factors": ai_scale_factors,
            "integration_level": integration_level
        }
        
        response = requests.post(f"{self.base_url}/api/estimate/cocomo-ai", json=data)
        return response.json()
    
    def estimate_fp_ai(self, traditional_fp, ai_functional_components, complexity_weights, integration_level):
        """Get FP-AI estimation."""
        data = {
            "traditional_fp": traditional_fp,
            "ai_functional_components": ai_functional_components,
            "complexity_weights": complexity_weights,
            "integration_level": integration_level
        }
        
        response = requests.post(f"{self.base_url}/api/estimate/fp-ai", json=data)
        return response.json()

# Example usage
if __name__ == "__main__":
    client = AIEstimationClient()
    
    # Example 1: Web application with Level 2 AI integration
    print("Example 1: E-commerce platform with AI chatbot")
    result = client.estimate_ucp_ai(
        uucw=120,
        uaw=15,
        ai_technical_factors={
            "t14_llm_integration": 3,
            "t15_ai_agent_complexity": 2,
            "t16_prompt_engineering": 4,
            "t17_ai_data_processing": 3,
            "t18_ai_model_management": 2
        },
        ai_environmental_factors={
            "e9_ai_team_experience": 4,
            "e10_ai_infrastructure": 3,
            "e11_ai_compliance_requirements": 2
        },
        integration_level=2
    )
    print(f"UCP-AI Estimated Effort: {result['results']['estimated_effort']} hours")
    print()
    
    # Example 2: Enterprise system with Level 3 AI integration  
    print("Example 2: Enterprise data analytics platform")
    result = client.estimate_cocomo_ai(
        size_kloc=75,
        ai_effort_multipliers={
            "rely_ai": 1.20,
            "cplx_ai": 1.45,
            "aiex_ai": 0.90,
            "aica_ai": 1.00,
            "airf_ai": 1.15
        },
        ai_scale_factors={
            "prec_ai": 3,
            "flex_ai": 4,
            "team_ai": 4
        },
        integration_level=3
    )
    print(f"COCOMO-AI Estimated Effort: {result['results']['estimated_effort']} person-months")
    print()
    
    # Example 3: AI-native application with Level 4 integration
    print("Example 3: AI-native content generation platform")
    result = client.estimate_fp_ai(
        traditional_fp=450,
        ai_functional_components={
            "ai_external_interface": 15,
            "ai_processing_function": 25,
            "ai_data_store": 12,
            "ai_model_management": 8
        },
        complexity_weights={
            "low": 3,
            "average": 4,
            "high": 6
        },
        integration_level=4
    )
    print(f"FP-AI Estimated Effort: {result['results']['estimated_effort']} function points")
    print()
    
    # Comparison example
    print("Comparison: Same project using all three methodologies")
    print("-" * 60)
    
    # Small mobile app with Level 1 AI integration
    ucp_result = client.estimate_ucp_ai(80, 12, 
        {"t14_llm_integration": 2, "t15_ai_agent_complexity": 1, "t16_prompt_engineering": 3, "t17_ai_data_processing": 2, "t18_ai_model_management": 2},
        {"e9_ai_team_experience": 3, "e10_ai_infrastructure": 4, "e11_ai_compliance_requirements": 1},
        1
    )
    
    cocomo_result = client.estimate_cocomo_ai(25,
        {"rely_ai": 1.05, "cplx_ai": 1.15, "aiex_ai": 0.95, "aica_ai": 0.90, "airf_ai": 1.00},
        {"prec_ai": 4, "flex_ai": 3, "team_ai": 4},
        1
    )
    
    fp_result = client.estimate_fp_ai(180,
        {"ai_external_interface": 4, "ai_processing_function": 6, "ai_data_store": 3, "ai_model_management": 2},
        {"low": 3, "average": 4, "high": 6},
        1
    )
    
    print(f"UCP-AI: {ucp_result['results']['estimated_effort']:.1f} hours")
    print(f"COCOMO-AI: {cocomo_result['results']['estimated_effort']:.1f} person-months")
    print(f"FP-AI: {fp_result['results']['estimated_effort']:.1f} function points")