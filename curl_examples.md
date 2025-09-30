# cURL Examples for AI-Enhanced Software Effort Estimation API

## Health Check
```bash
curl -X GET http://localhost:5000/
```

## UCP-AI Estimation
```bash
curl -X POST http://localhost:5000/api/estimate/ucp-ai \
  -H "Content-Type: application/json" \
  -d '{
    "uucw": 150,
    "uaw": 25,
    "ai_technical_factors": {
      "t14_llm_integration": 4,
      "t15_ai_agent_complexity": 3,
      "t16_prompt_engineering": 5,
      "t17_ai_data_processing": 3,
      "t18_ai_model_management": 4
    },
    "ai_environmental_factors": {
      "e9_ai_team_experience": 3,
      "e10_ai_infrastructure": 4,
      "e11_ai_compliance_requirements": 2
    },
    "integration_level": 3
  }'
```

## COCOMO-AI Estimation
```bash
curl -X POST http://localhost:5000/api/estimate/cocomo-ai \
  -H "Content-Type: application/json" \
  -d '{
    "size_kloc": 50,
    "ai_effort_multipliers": {
      "rely_ai": 1.15,
      "cplx_ai": 1.30,
      "aiex_ai": 0.85,
      "aica_ai": 0.95,
      "airf_ai": 1.10
    },
    "ai_scale_factors": {
      "prec_ai": 4,
      "flex_ai": 3,
      "team_ai": 4
    },
    "integration_level": 2
  }'
```

## FP-AI Estimation
```bash  
curl -X POST http://localhost:5000/api/estimate/fp-ai \
  -H "Content-Type: application/json" \
  -d '{
    "traditional_fp": 280,
    "ai_functional_components": {
      "ai_external_interface": 8,
      "ai_processing_function": 12,
      "ai_data_store": 6,
      "ai_model_management": 4
    },
    "complexity_weights": {
      "low": 3,
      "average": 4,
      "high": 6
    },
    "integration_level": 3
  }'
```

## Response Example
```json
{
  "success": true,
  "method": "UCP-AI",
  "input_parameters": {
    "uucw": 150,
    "uaw": 25,
    "integration_level": 3
  },
  "results": {
    "estimated_effort": 1542.75,
    "integration_level": 3,
    "methodology_specific_metrics": {
      "tcf_ai": 0.729,
      "ef_ai": 1.305,
      "iaf": 1.5,
      "base_ucp": 175
    }
  }
}
```