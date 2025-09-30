#!/usr/bin/env python3
"""
Complete testing script for AI-Enhanced Software Effort Estimation methodologies.
Tests all traditional + AI factors for each methodology.
"""

import sys
import traceback

# Import the estimation engine from app.py
sys.path.append('.')
from app import AIEstimationEngine

def test_complete_ucp_ai():
    """Test UCP-AI methodology with complete traditional + AI factors."""
    print("Testing Complete UCP-AI methodology...")
    
    try:
        # Test case: Medium complexity web application with AI chatbot
        result = AIEstimationEngine.calculate_ucp_ai(
            uucw=150,
            uaw=25,
            # Traditional Technical Factors (T1-T13) - scale 0-5
            traditional_technical_factors={
                't1_distributed_system': 4,      # High - web application
                't2_response_time': 3,           # Average response requirements
                't3_end_user_efficiency': 4,     # Important for UX
                't4_complex_processing': 3,      # Moderate business logic
                't5_reusable_code': 4,          # High reusability planned
                't6_easy_install': 2,           # Standard deployment
                't7_easy_use': 5,               # Very important - user-facing
                't8_portability': 3,            # Cross-platform requirements
                't9_easy_change': 4,            # Agile development
                't10_concurrent_use': 4,        # Multiple users expected
                't11_security_features': 5,     # High security requirements
                't12_third_party': 3,           # Some external integrations
                't13_training_needs': 2         # Minimal training required
            },
            # Traditional Environmental Factors (E1-E8) - scale 0-5
            traditional_environmental_factors={
                'e1_familiar_methodology': 4,    # Team knows Agile well
                'e2_application_experience': 3,  # Some web app experience
                'e3_paradigm_experience': 4,     # Good OOP experience
                'e4_lead_analyst_capability': 4, # Strong technical lead
                'e5_motivation': 5,              # High team motivation
                'e6_stable_requirements': 3,     # Requirements somewhat stable
                'e7_part_time_workers': 1,       # Mostly full-time team
                'e8_difficult_language': 2       # Using familiar technologies
            },
            # AI Technical Factors (T14-T18) - scale 0-5
            ai_technical_factors={
                't14_llm_integration': 3,        # Moderate - chatbot integration
                't15_ai_agent_complexity': 2,    # Simple single agent
                't16_prompt_engineering': 4,     # Important for chatbot quality
                't17_ai_data_processing': 3,     # User data preparation needed
                't18_ai_model_management': 2     # Using external API (OpenAI)
            },
            # AI Environmental Factors (E9-E11) - scale 0-5  
            ai_environmental_factors={
                'e9_ai_team_experience': 2,       # Limited AI experience
                'e10_ai_infrastructure': 4,      # Good cloud infrastructure
                'e11_ai_compliance_requirements': 3 # Moderate compliance needs
            },
            integration_level=2  # Process Automation level
        )
        
        print(f"  Web App with AI Chatbot (Level 2): {result['estimated_effort']} person-hours")
        metrics = result['methodology_specific_metrics']
        print(f"    TCF-AI: {metrics['tcf_ai']}")
        print(f"    EF-AI: {metrics['ef_ai']}")
        print(f"    Traditional TCF Sum: {metrics['traditional_tcf_sum']}")
        print(f"    AI TCF Sum: {metrics['ai_tcf_sum']}")
        print(f"    Traditional EF Sum: {metrics['traditional_ef_sum']}")
        print(f"    AI EF Sum: {metrics['ai_ef_sum']}")
        print("  Complete UCP-AI: PASSED")
        return True
        
    except Exception as e:
        print(f"  Complete UCP-AI: FAILED - {str(e)}")
        traceback.print_exc()
        return False

def test_complete_cocomo_ai():
    """Test COCOMO-AI methodology with complete traditional + AI factors."""
    print("\nTesting Complete COCOMO-AI methodology...")
    
    try:
        # Test case: Enterprise AI platform 
        result = AIEstimationEngine.calculate_cocomo_ai(
            size_kloc=75,
            # Traditional Effort Multipliers (15 standard COCOMO factors)
            traditional_effort_multipliers={
                'rely': 1.15,    # High reliability required
                'data': 1.08,    # Large database size
                'cplx': 1.17,    # Above average complexity
                'ruse': 1.07,    # Some reuse expected
                'docu': 1.11,    # Above average documentation
                'time': 1.11,    # Some time constraints
                'stor': 1.05,    # Some storage constraints
                'pvol': 1.04,    # Stable platform
                'acap': 0.85,    # High analyst capability
                'pcap': 0.88,    # High programmer capability
                'pcon': 0.90,    # Good personnel continuity
                'apex': 0.95,    # Good application experience
                'plex': 0.91,    # High platform experience
                'ltex': 0.91,    # High language/tools experience
                'tool': 0.90     # Strong development tools
            },
            # AI Effort Multipliers (5 AI-specific factors)
            ai_effort_multipliers={
                'rely_ai': 1.15,  # High reliability for AI components
                'cplx_ai': 1.34,  # High AI algorithmic complexity
                'aiex_ai': 0.95,  # Some AI experience
                'aica_ai': 0.90,  # Good AI tools/infrastructure
                'airf_ai': 1.10   # Adequate AI computational resources
            },
            # Traditional Scale Factors (5 standard COCOMO II factors)
            traditional_scale_factors={
                'prec': 3,  # Some precedentedness
                'flex': 4,  # High development flexibility
                'resl': 3,  # Some architecture/risk resolution
                'team': 4,  # High team cohesion
                'pmat': 3   # Some process maturity
            },
            # AI Scale Factors (3 AI-specific factors)
            ai_scale_factors={
                'prec_ai': 3,  # Some AI project precedent
                'flex_ai': 3,  # Moderate AI requirement flexibility
                'team_ai': 4   # Good AI/software team integration
            },
            integration_level=3  # Architectural Integration level
        )
        
        print(f"  Enterprise AI Platform (75 KLOC, Level 3): {result['estimated_effort']} person-months")
        metrics = result['methodology_specific_metrics']
        print(f"    Scale Factor B: {metrics['scale_factor_b']}")
        print(f"    Traditional EAF: {metrics['traditional_eaf']}")
        print(f"    AI EAF: {metrics['ai_eaf']}")
        print(f"    Combined EAF: {metrics['combined_eaf']}")
        print(f"    Traditional SF Sum: {metrics['traditional_sf_sum']}")
        print(f"    AI SF Sum: {metrics['ai_sf_sum']}")
        print("  Complete COCOMO-AI: PASSED")
        return True
        
    except Exception as e:
        print(f"  Complete COCOMO-AI: FAILED - {str(e)}")
        traceback.print_exc()
        return False

def test_complete_fp_ai():
    """Test FP-AI methodology with complete traditional + AI functional components."""
    print("\nTesting Complete FP-AI methodology...")
    
    try:
        # Test case: AI-enhanced data analytics platform
        result = AIEstimationEngine.calculate_fp_ai(
            # Traditional Functional Components
            traditional_functional_components={
                'external_inputs': {      # User input forms, data entry
                    'simple': 5,
                    'average': 8, 
                    'complex': 3
                },
                'external_outputs': {     # Reports, dashboards
                    'simple': 3,
                    'average': 7,
                    'complex': 5
                },
                'external_inquiries': {   # User queries, searches
                    'simple': 8,
                    'average': 4,
                    'complex': 2
                },
                'internal_files': {       # Database tables, data stores
                    'simple': 2,
                    'average': 6,
                    'complex': 4
                },
                'external_interfaces': {  # Third-party integrations
                    'simple': 3,
                    'average': 4,
                    'complex': 2
                }
            },
            # AI Functional Components
            ai_functional_components={
                'ai_external_interface': {  # LLM APIs, ML service integrations
                    'simple': 2,
                    'average': 4,
                    'complex': 6
                },
                'ai_processing_function': { # ML inference, data analysis
                    'simple': 1,
                    'average': 5,
                    'complex': 8
                },
                'ai_data_store': {         # Vector databases, model storage
                    'simple': 2,
                    'average': 3,
                    'complex': 4
                },
                'ai_model_management': {   # Model lifecycle, versioning
                    'simple': 1,
                    'average': 2,
                    'complex': 3
                }
            },
            # Traditional General System Characteristics (14 factors, scale 0-5)
            traditional_gsc_factors={
                'data_communications': 4,        # Significant data transfer
                'distributed_processing': 5,    # High distribution
                'performance': 4,               # Important performance
                'heavily_used_config': 3,       # Moderate usage
                'transaction_rate': 4,          # High transaction volume
                'online_data_entry': 5,         # Extensive online entry
                'end_user_efficiency': 5,       # Critical for users
                'online_update': 4,             # Significant online updates
                'complex_processing': 4,        # Complex business logic
                'reusability': 4,              # High reuse requirements
                'installation_ease': 3,         # Standard installation
                'operational_ease': 4,         # Important operability
                'multiple_sites': 3,           # Some multi-site deployment
                'facilitate_change': 5         # High change facilitation
            },
            # AI Complexity Factors (additional factors for AI systems)
            ai_complexity_factors={
                'ai_model_complexity': 4,       # Complex ML models
                'ai_data_complexity': 5,       # High data complexity
                'ai_integration_complexity': 4, # Significant AI integration
                'ai_performance_requirements': 5, # Critical AI performance
                'ai_interpretability': 3       # Moderate explainability needs
            },
            integration_level=3  # Architectural Integration level
        )
        
        print(f"  AI Analytics Platform (Level 3): {result['estimated_effort']} function points")
        metrics = result['methodology_specific_metrics']
        print(f"    Traditional UFP: {metrics['traditional_ufp']}")
        print(f"    AI UFP: {metrics['ai_ufp']}")
        print(f"    Total UFP: {metrics['total_ufp']}")
        print(f"    VAF-AI: {metrics['vaf_ai']}")
        print(f"    Traditional GSC Sum: {metrics['traditional_gsc_sum']}")
        print(f"    AI Complexity Sum: {metrics['ai_complexity_sum']}")
        print("  Complete FP-AI: PASSED")
        return True
        
    except Exception as e:
        print(f"  Complete FP-AI: FAILED - {str(e)}")
        traceback.print_exc()
        return False

def test_methodology_comparison():
    """Compare all three methodologies for the same conceptual project."""
    print("\nTesting Methodology Comparison...")
    print("Same project estimated with all three methodologies:")
    print("Project: Medium e-commerce platform with AI recommendations (Level 2)")
    
    try:
        # UCP-AI estimation
        ucp_result = AIEstimationEngine.calculate_ucp_ai(
            uucw=120, uaw=18,
            traditional_technical_factors={'t1_distributed_system': 4, 't2_response_time': 4, 't3_end_user_efficiency': 5, 't4_complex_processing': 3, 't5_reusable_code': 3, 't6_easy_install': 3, 't7_easy_use': 5, 't8_portability': 3, 't9_easy_change': 4, 't10_concurrent_use': 5, 't11_security_features': 5, 't12_third_party': 4, 't13_training_needs': 2},
            traditional_environmental_factors={'e1_familiar_methodology': 4, 'e2_application_experience': 4, 'e3_paradigm_experience': 4, 'e4_lead_analyst_capability': 3, 'e5_motivation': 4, 'e6_stable_requirements': 3, 'e7_part_time_workers': 1, 'e8_difficult_language': 2},
            ai_technical_factors={'t14_llm_integration': 3, 't15_ai_agent_complexity': 2, 't16_prompt_engineering': 3, 't17_ai_data_processing': 4, 't18_ai_model_management': 3},
            ai_environmental_factors={'e9_ai_team_experience': 3, 'e10_ai_infrastructure': 4, 'e11_ai_compliance_requirements': 2},
            integration_level=2
        )
        
        # COCOMO-AI estimation  
        cocomo_result = AIEstimationEngine.calculate_cocomo_ai(
            size_kloc=45,
            traditional_effort_multipliers={'rely': 1.10, 'data': 1.08, 'cplx': 1.15, 'ruse': 1.00, 'docu': 1.00, 'time': 1.11, 'stor': 1.00, 'pvol': 1.00, 'acap': 0.90, 'pcap': 0.90, 'pcon': 0.95, 'apex': 0.90, 'plex': 0.95, 'ltex': 0.95, 'tool': 0.95},
            ai_effort_multipliers={'rely_ai': 1.10, 'cplx_ai': 1.25, 'aiex_ai': 0.95, 'aica_ai': 0.95, 'airf_ai': 1.05},
            traditional_scale_factors={'prec': 4, 'flex': 4, 'resl': 3, 'team': 4, 'pmat': 3},
            ai_scale_factors={'prec_ai': 3, 'flex_ai': 4, 'team_ai': 4},
            integration_level=2
        )
        
        # FP-AI estimation
        fp_result = AIEstimationEngine.calculate_fp_ai(
            traditional_functional_components={
                'external_inputs': {'simple': 8, 'average': 12, 'complex': 5},
                'external_outputs': {'simple': 6, 'average': 10, 'complex': 8},
                'external_inquiries': {'simple': 15, 'average': 8, 'complex': 4},
                'internal_files': {'simple': 3, 'average': 8, 'complex': 6},
                'external_interfaces': {'simple': 5, 'average': 6, 'complex': 3}
            },
            ai_functional_components={
                'ai_external_interface': {'simple': 2, 'average': 4, 'complex': 2},
                'ai_processing_function': {'simple': 1, 'average': 6, 'complex': 3},
                'ai_data_store': {'simple': 2, 'average': 4, 'complex': 2},
                'ai_model_management': {'simple': 2, 'average': 2, 'complex': 1}
            },
            traditional_gsc_factors={'data_communications': 4, 'distributed_processing': 4, 'performance': 4, 'heavily_used_config': 4, 'transaction_rate': 5, 'online_data_entry': 5, 'end_user_efficiency': 5, 'online_update': 4, 'complex_processing': 3, 'reusability': 3, 'installation_ease': 3, 'operational_ease': 4, 'multiple_sites': 2, 'facilitate_change': 4},
            ai_complexity_factors={'ai_model_complexity': 3, 'ai_data_complexity': 4, 'ai_integration_complexity': 3, 'ai_performance_requirements': 4, 'ai_interpretability': 2},
            integration_level=2
        )
        
        print(f"  UCP-AI: {ucp_result['estimated_effort']} person-hours")
        print(f"  COCOMO-AI: {cocomo_result['estimated_effort']} person-months") 
        print(f"  FP-AI: {fp_result['estimated_effort']} function points")
        print("  Methodology Comparison: PASSED")
        return True
        
    except Exception as e:
        print(f"  Methodology Comparison: FAILED - {str(e)}")
        traceback.print_exc()
        return False

def main():
    """Run all complete methodology tests."""
    print("AI-Enhanced Software Effort Estimation - Complete Testing")
    print("=" * 65)
    
    tests_passed = 0
    total_tests = 4
    
    # Run comprehensive methodology tests
    if test_complete_ucp_ai():
        tests_passed += 1
    
    if test_complete_cocomo_ai():
        tests_passed += 1
        
    if test_complete_fp_ai():
        tests_passed += 1
        
    if test_methodology_comparison():
        tests_passed += 1
    
    print("\n" + "=" * 65)
    print(f"Complete Test Results: {tests_passed}/{total_tests} tests passed")
    
    if tests_passed == total_tests:
        print("All complete methodologies with traditional + AI factors working correctly!")
        return True
    else:
        print("Some tests failed. Check the error messages above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)