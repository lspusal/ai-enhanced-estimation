#!/usr/bin/env python3
"""
AI-Enhanced Software Effort Estimation API

Complete implementation of UCP-AI, COCOMO-AI, and FP-AI methodologies
with traditional + AI-enhanced factors for estimating software effort 
in AI-enhanced development projects.

Author: Research Team
License: MIT
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import logging
from typing import Dict, Any

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

class AIEstimationEngine:
    """Core estimation engine implementing the three AI-enhanced methodologies."""
    
    @staticmethod
    def get_integration_adjustment_factor(level: int) -> float:
        """
        Calculate Integration Adjustment Factor (IAF) based on AI integration level.
        
        Args:
            level (int): AI integration level (1-4)
            
        Returns:
            float: Integration adjustment factor
        """
        iaf_mapping = {
            1: 1.1,  # Development Assistance
            2: 1.3,  # Process Automation  
            3: 1.5,  # Architectural Integration
            4: 1.7   # LLM-Native Systems
        }
        return iaf_mapping.get(level, 1.0)
    
    @staticmethod
    def calculate_ucp_ai(uucw: float, uaw: float, 
                        traditional_technical_factors: Dict[str, int],
                        traditional_environmental_factors: Dict[str, int],
                        ai_technical_factors: Dict[str, int], 
                        ai_environmental_factors: Dict[str, int], 
                        integration_level: int) -> Dict[str, Any]:
        """
        Calculate UCP-AI estimation with complete traditional + AI factors.
        
        Formula: UCP-AI = (UUCW + UAW) × TCF-AI × EF-AI × IAF
        """
        try:
            # Traditional Technical Complexity Factors (T1-T13)
            traditional_tcf_weights = {
                't1_distributed_system': 2.0,
                't2_response_time': 1.0, 
                't3_end_user_efficiency': 1.0,
                't4_complex_processing': 1.0,
                't5_reusable_code': 1.0,
                't6_easy_install': 0.5,
                't7_easy_use': 0.5,
                't8_portability': 2.0,
                't9_easy_change': 1.0,
                't10_concurrent_use': 1.0,
                't11_security_features': 1.0,
                't12_third_party': 1.0,
                't13_training_needs': 1.0
            }
            
            # AI-specific Technical Complexity Factors (T14-T18)
            ai_tcf_weights = {
                't14_llm_integration': 1.2,
                't15_ai_agent_complexity': 1.4,  
                't16_prompt_engineering': 1.0,
                't17_ai_data_processing': 1.1,
                't18_ai_model_management': 1.3
            }
            
            # Calculate combined TCF
            traditional_tcf_sum = sum(traditional_technical_factors.get(factor, 0) * weight 
                                    for factor, weight in traditional_tcf_weights.items())
            ai_tcf_sum = sum(ai_technical_factors.get(factor, 0) * weight 
                           for factor, weight in ai_tcf_weights.items())
            
            total_tcf_sum = traditional_tcf_sum + ai_tcf_sum
            tcf_ai = 0.6 + (total_tcf_sum / 100)
            
            # Traditional Environmental Factors (E1-E8)
            traditional_ef_weights = {
                'e1_familiar_methodology': 1.5,
                'e2_application_experience': 0.5,
                'e3_paradigm_experience': 1.0,
                'e4_lead_analyst_capability': 0.5,
                'e5_motivation': 1.0,
                'e6_stable_requirements': 2.0,
                'e7_part_time_workers': -1.0,
                'e8_difficult_language': -1.0
            }
            
            # AI Environmental Factors (E9-E11)
            ai_ef_weights = {
                'e9_ai_team_experience': 1.6,
                'e10_ai_infrastructure': 1.3,
                'e11_ai_compliance_requirements': 1.1
            }
            
            # Calculate combined EF
            traditional_ef_sum = sum(traditional_environmental_factors.get(factor, 0) * weight 
                                   for factor, weight in traditional_ef_weights.items())
            ai_ef_sum = sum(ai_environmental_factors.get(factor, 0) * weight 
                          for factor, weight in ai_ef_weights.items())
            
            total_ef_sum = traditional_ef_sum + ai_ef_sum
            ef_ai = 1.4 - (total_ef_sum / 100)
            
            # Get Integration Adjustment Factor
            iaf = AIEstimationEngine.get_integration_adjustment_factor(integration_level)
            
            # Calculate UCP-AI
            ucp_ai = (uucw + uaw) * tcf_ai * ef_ai * iaf
            
            return {
                'estimated_effort': round(ucp_ai, 2),
                'integration_level': integration_level,
                'methodology_specific_metrics': {
                    'tcf_ai': round(tcf_ai, 3),
                    'ef_ai': round(ef_ai, 3), 
                    'iaf': iaf,
                    'base_ucp': uucw + uaw,
                    'traditional_tcf_sum': traditional_tcf_sum,
                    'ai_tcf_sum': ai_tcf_sum,
                    'traditional_ef_sum': traditional_ef_sum,
                    'ai_ef_sum': ai_ef_sum
                }
            }
            
        except Exception as e:
            logger.error("UCP-AI calculation error: %s", str(e))
            raise ValueError(f"Invalid parameters for UCP-AI calculation: {str(e)}") from e
    
    @staticmethod
    def calculate_cocomo_ai(size_kloc: float, 
                           traditional_effort_multipliers: Dict[str, float],
                           ai_effort_multipliers: Dict[str, float],
                           traditional_scale_factors: Dict[str, int],
                           ai_scale_factors: Dict[str, int], 
                           integration_level: int) -> Dict[str, Any]:
        """
        Calculate COCOMO-AI estimation with complete traditional + AI factors.
        
        Formula: Effort = A × Size^B × EAF-AI × IAF
        """
        try:
            # COCOMO constants
            A = 2.4  # Base constant
            
            # Calculate Scale Factor B (traditional + AI)
            traditional_sf_sum = sum(traditional_scale_factors.values())
            ai_sf_sum = sum(ai_scale_factors.values()) 
            total_sf_sum = traditional_sf_sum + ai_sf_sum
            B = 1.01 + 0.01 * total_sf_sum
            
            # Calculate combined Effort Adjustment Factor
            traditional_eaf = 1.0
            for multiplier in traditional_effort_multipliers.values():
                traditional_eaf *= multiplier
                
            ai_eaf = 1.0
            for multiplier in ai_effort_multipliers.values():
                ai_eaf *= multiplier
            
            combined_eaf = traditional_eaf * ai_eaf
            
            # Get Integration Adjustment Factor
            iaf = AIEstimationEngine.get_integration_adjustment_factor(integration_level)
            
            # Calculate COCOMO-AI effort (person-months)
            effort = A * (size_kloc ** B) * combined_eaf * iaf
            
            return {
                'estimated_effort': round(effort, 2),
                'integration_level': integration_level,
                'methodology_specific_metrics': {
                    'scale_factor_b': round(B, 3),
                    'traditional_eaf': round(traditional_eaf, 3),
                    'ai_eaf': round(ai_eaf, 3),
                    'combined_eaf': round(combined_eaf, 3),
                    'iaf': iaf,
                    'base_effort': round(A * (size_kloc ** B), 2),
                    'traditional_sf_sum': traditional_sf_sum,
                    'ai_sf_sum': ai_sf_sum
                }
            }
            
        except Exception as e:
            logger.error("COCOMO-AI calculation error: %s", str(e))
            raise ValueError(f"Invalid parameters for COCOMO-AI calculation: {str(e)}") from e
    
    @staticmethod
    def calculate_fp_ai(traditional_functional_components: Dict[str, Dict[str, int]],
                       ai_functional_components: Dict[str, Dict[str, int]],
                       traditional_gsc_factors: Dict[str, int],
                       ai_complexity_factors: Dict[str, int],
                       integration_level: int) -> Dict[str, Any]:
        """
        Calculate FP-AI estimation with complete traditional + AI functional components.
        
        Formula: FP-AI = (UFP + AI-UFP) × VAF-AI × IAF
        """
        try:
            # Traditional Function Point weights
            traditional_fp_weights = {
                'external_inputs': {'simple': 3, 'average': 4, 'complex': 6},
                'external_outputs': {'simple': 4, 'average': 5, 'complex': 7},
                'external_inquiries': {'simple': 3, 'average': 4, 'complex': 6},
                'internal_files': {'simple': 7, 'average': 10, 'complex': 15},
                'external_interfaces': {'simple': 5, 'average': 7, 'complex': 10}
            }
            
            # AI Function Point weights  
            ai_fp_weights = {
                'ai_external_interface': {'simple': 4, 'average': 6, 'complex': 9},
                'ai_processing_function': {'simple': 5, 'average': 8, 'complex': 13},
                'ai_data_store': {'simple': 5, 'average': 8, 'complex': 12},
                'ai_model_management': {'simple': 3, 'average': 6, 'complex': 10}
            }
            
            # Calculate Traditional UFP
            traditional_ufp = 0
            for component, complexities in traditional_functional_components.items():
                if component in traditional_fp_weights:
                    weights = traditional_fp_weights[component]
                    for complexity, count in complexities.items():
                        if complexity in weights:
                            traditional_ufp += count * weights[complexity]
            
            # Calculate AI UFP
            ai_ufp = 0
            for component, complexities in ai_functional_components.items():
                if component in ai_fp_weights:
                    weights = ai_fp_weights[component]
                    for complexity, count in complexities.items():
                        if complexity in weights:
                            ai_ufp += count * weights[complexity]
            
            total_ufp = traditional_ufp + ai_ufp
            
            # Calculate Value Adjustment Factor (VAF)
            # Traditional GSC (General System Characteristics) factors
            traditional_gsc_sum = sum(traditional_gsc_factors.values())
            ai_complexity_sum = sum(ai_complexity_factors.values())
            
            total_complexity_sum = traditional_gsc_sum + ai_complexity_sum
            vaf_ai = 0.65 + (total_complexity_sum / 100)
            
            # Get Integration Adjustment Factor
            iaf = AIEstimationEngine.get_integration_adjustment_factor(integration_level)
            
            # Calculate FP-AI
            fp_ai = total_ufp * vaf_ai * iaf
            
            return {
                'estimated_effort': round(fp_ai, 2),
                'integration_level': integration_level,
                'methodology_specific_metrics': {
                    'traditional_ufp': traditional_ufp,
                    'ai_ufp': ai_ufp,
                    'total_ufp': total_ufp,
                    'vaf_ai': round(vaf_ai, 3),
                    'iaf': iaf,
                    'traditional_gsc_sum': traditional_gsc_sum,
                    'ai_complexity_sum': ai_complexity_sum
                }
            }
            
        except Exception as e:
            logger.error("FP-AI calculation error: %s", str(e))
            raise ValueError(f"Invalid parameters for FP-AI calculation: {str(e)}") from e

@app.route('/', methods=['GET'])
def health_check():
    """API health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'message': 'AI-Enhanced Software Effort Estimation API',
        'methods': ['UCP-AI', 'COCOMO-AI', 'FP-AI'],
        'endpoints': [
            '/api/estimate/ucp-ai',
            '/api/estimate/cocomo-ai', 
            '/api/estimate/fp-ai'
        ]
    })

@app.route('/api/estimate/ucp-ai', methods=['POST'])
def estimate_ucp_ai():
    """UCP-AI estimation endpoint."""
    try:
        data = request.get_json()
        
        # Validate required parameters
        required_params = [
            'uucw', 'uaw', 
            'traditional_technical_factors', 'traditional_environmental_factors',
            'ai_technical_factors', 'ai_environmental_factors', 
            'integration_level'
        ]
        missing_params = [param for param in required_params if param not in data]
        
        if missing_params:
            return jsonify({
                'success': False,
                'error': f'Missing required parameters: {missing_params}'
            }), 400
        
        # Validate integration level
        if data['integration_level'] not in [1, 2, 3, 4]:
            return jsonify({
                'success': False,
                'error': 'Integration level must be between 1 and 4'
            }), 400
        
        # Calculate UCP-AI
        results = AIEstimationEngine.calculate_ucp_ai(
            uucw=float(data['uucw']),
            uaw=float(data['uaw']),
            traditional_technical_factors=data['traditional_technical_factors'],
            traditional_environmental_factors=data['traditional_environmental_factors'],
            ai_technical_factors=data['ai_technical_factors'],
            ai_environmental_factors=data['ai_environmental_factors'],
            integration_level=int(data['integration_level'])
        )
        
        return jsonify({
            'success': True,
            'method': 'UCP-AI',
            'input_parameters': data,
            'results': results
        })
        
    except ValueError as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    except Exception as e:
        logger.error("UCP-AI endpoint error: %s", str(e))
        return jsonify({'success': False, 'error': 'Internal server error'}), 500

@app.route('/api/estimate/cocomo-ai', methods=['POST'])  
def estimate_cocomo_ai():
    """COCOMO-AI estimation endpoint."""
    try:
        data = request.get_json()
        
        # Validate required parameters
        required_params = [
            'size_kloc', 
            'traditional_effort_multipliers', 'ai_effort_multipliers',
            'traditional_scale_factors', 'ai_scale_factors', 
            'integration_level'
        ]
        missing_params = [param for param in required_params if param not in data]
        
        if missing_params:
            return jsonify({
                'success': False,
                'error': f'Missing required parameters: {missing_params}'
            }), 400
        
        # Validate integration level
        if data['integration_level'] not in [1, 2, 3, 4]:
            return jsonify({
                'success': False,
                'error': 'Integration level must be between 1 and 4'
            }), 400
        
        # Calculate COCOMO-AI
        results = AIEstimationEngine.calculate_cocomo_ai(
            size_kloc=float(data['size_kloc']),
            traditional_effort_multipliers=data['traditional_effort_multipliers'],
            ai_effort_multipliers=data['ai_effort_multipliers'],
            traditional_scale_factors=data['traditional_scale_factors'],
            ai_scale_factors=data['ai_scale_factors'], 
            integration_level=int(data['integration_level'])
        )
        
        return jsonify({
            'success': True,
            'method': 'COCOMO-AI',
            'input_parameters': data,
            'results': results
        })
        
    except ValueError as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    except Exception as e:
        logger.error("COCOMO-AI endpoint error: %s", str(e))
        return jsonify({'success': False, 'error': 'Internal server error'}), 500

@app.route('/api/estimate/fp-ai', methods=['POST'])
def estimate_fp_ai():
    """FP-AI estimation endpoint."""
    try:
        data = request.get_json()
        
        # Validate required parameters
        required_params = [
            'traditional_functional_components', 'ai_functional_components',
            'traditional_gsc_factors', 'ai_complexity_factors', 
            'integration_level'
        ]
        missing_params = [param for param in required_params if param not in data]
        
        if missing_params:
            return jsonify({
                'success': False,
                'error': f'Missing required parameters: {missing_params}'
            }), 400
        
        # Validate integration level
        if data['integration_level'] not in [1, 2, 3, 4]:
            return jsonify({
                'success': False,
                'error': 'Integration level must be between 1 and 4'
            }), 400
        
        # Calculate FP-AI
        results = AIEstimationEngine.calculate_fp_ai(
            traditional_functional_components=data['traditional_functional_components'],
            ai_functional_components=data['ai_functional_components'],
            traditional_gsc_factors=data['traditional_gsc_factors'],
            ai_complexity_factors=data['ai_complexity_factors'],
            integration_level=int(data['integration_level'])
        )
        
        return jsonify({
            'success': True,
            'method': 'FP-AI',
            'input_parameters': data,
            'results': results
        })
        
    except ValueError as e:
        return jsonify({'success': False, 'error': str(e)}), 400
    except Exception as e:
        logger.error("FP-AI endpoint error: %s", str(e))
        return jsonify({'success': False, 'error': 'Internal server error'}), 500

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({
        'success': False,
        'error': 'Endpoint not found',
        'available_endpoints': [
            '/',
            '/api/estimate/ucp-ai',
            '/api/estimate/cocomo-ai',
            '/api/estimate/fp-ai'
        ]
    }), 404

@app.errorhandler(405)
def method_not_allowed(error):
    """Handle 405 errors.""" 
    return jsonify({
        'success': False,
        'error': 'Method not allowed',
        'allowed_methods': ['GET', 'POST']
    }), 405

if __name__ == '__main__':
    logger.info("Starting AI-Enhanced Software Effort Estimation API")
    logger.info("Available at: http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)