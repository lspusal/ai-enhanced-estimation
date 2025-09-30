# AI-Enhanced Software Effort Estimation API

This Flask API implements three AI-enhanced software effort estimation methodologies that extend traditional approaches with AI-specific factors and considerations.

## Methodologies Implemented

### 1. UCP-AI (Use Case Points with AI Enhancement)
Extends traditional Use Case Points methodology with:

**Traditional Factors (T1-T13):**
- T1: Distributed System complexity
- T2: Response time requirements  
- T3: End-user efficiency needs
- T4: Complex processing requirements
- T5: Reusable code requirements
- T6: Easy installation needs
- T7: Easy use requirements
- T8: Portability needs
- T9: Easy change requirements
- T10: Concurrent use needs
- T11: Security features requirements
- T12: Third-party software usage
- T13: Special user training needs

**Traditional Environmental (E1-E8):**
- E1: Familiar with methodology
- E2: Application experience
- E3: Object-oriented paradigm experience
- E4: Lead analyst capability
- E5: Motivation level
- E6: Stable requirements
- E7: Part-time workers
- E8: Difficult programming language

**AI-Specific Technical Factors (T14-T18):**
- T14: LLM integration complexity
- T15: AI agent complexity
- T16: Prompt engineering requirements
- T17: AI data processing needs
- T18: AI model management complexity

**AI-Specific Environmental Factors (E9-E11):**
- E9: AI team experience
- E10: AI infrastructure maturity
- E11: AI compliance requirements

### 2. COCOMO-AI (COCOMO II with AI Enhancement)
Extends COCOMO II methodology with:

**Traditional Effort Multipliers (15 factors):**
- RELY: Required software reliability
- DATA: Database size
- CPLX: Product complexity
- RUSE: Required reusability
- DOCU: Documentation match to life-cycle needs
- TIME: Execution time constraint
- STOR: Main storage constraint
- PVOL: Platform volatility
- ACAP: Analyst capability
- PCAP: Programmer capability
- PCON: Personnel continuity
- APEX: Applications experience
- PLEX: Platform experience
- LTEX: Language and tool experience
- TOOL: Use of software tools

**AI-Specific Effort Multipliers (5 factors):**
- RELY-AI: AI system reliability requirements
- CPLX-AI: AI algorithmic complexity
- AIEX-AI: Team AI experience
- AICA-AI: AI tools and infrastructure capability
- AIRF-AI: AI computational resource factors

**Traditional Scale Factors (5 factors):**
- PREC: Precedentedness
- FLEX: Development flexibility
- RESL: Architecture/risk resolution
- TEAM: Team cohesion
- PMAT: Process maturity

**AI Scale Factors (3 factors):**
- PREC-AI: AI project precedentedness
- FLEX-AI: AI requirements flexibility
- TEAM-AI: AI/software team integration

### 3. FP-AI (Function Points with AI Enhancement)
Extends traditional Function Points methodology with:

**Traditional Functional Components:**
- External Inputs (EI)
- External Outputs (EO)
- External Inquiries (EQ)
- Internal Logical Files (ILF)
- External Interface Files (EIF)

**AI Functional Components:**
- AI External Interface: LLM APIs, ML service integrations
- AI Processing Function: ML inference, data analysis algorithms
- AI Data Store: Vector databases, model repositories
- AI Model Management: Model lifecycle, versioning systems

**Traditional GSC Factors (14 factors):**
- Data communications
- Distributed data processing
- Performance
- Heavily used configuration
- Transaction rate
- Online data entry
- End-user efficiency
- Online update
- Complex processing
- Reusability
- Installation ease
- Operational ease
- Multiple sites
- Facilitate change

**AI Complexity Factors (5 factors):**
- AI model complexity
- AI data complexity
- AI integration complexity
- AI performance requirements
- AI interpretability needs

## AI Integration Levels

All methodologies support four levels of AI integration:

1. **Development Assistance (Level 1)**: AI tools assist developers (code completion, documentation)
2. **Process Automation (Level 2)**: AI automates specific processes (testing, deployment)
3. **Architectural Integration (Level 3)**: AI is integrated into system architecture
4. **LLM-Native Systems (Level 4)**: Systems built around large language models

## Quick Start

### Prerequisites
- Python 3.7+
- pip

### Installation
```bash
# Clone or download the project
cd GitHub_final

# Install dependencies
pip install flask flask-cors

# Run the API
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Health Check
```
GET /
```
Returns API status and available methodologies.

### UCP-AI Estimation
```
POST /api/estimate/ucp-ai
```

**Request Body:**
```json
{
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
```

### COCOMO-AI Estimation
```
POST /api/estimate/cocomo-ai
```

**Request Body:**
```json
{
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
```

### FP-AI Estimation
```
POST /api/estimate/fp-ai
```

**Request Body:**
```json
{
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
```

## Response Format

All estimation endpoints return:

```json
{
    "methodology": "UCP-AI|COCOMO-AI|FP-AI",
    "estimated_effort": 305.66,
    "unit": "person-hours|person-months|function-points",
    "integration_level": 2,
    "integration_level_name": "Process Automation",
    "methodology_specific_metrics": {
        // Methodology-specific calculation details
    },
    "calculation_timestamp": "2024-01-15T10:30:00Z"
}
```

### Testing

Run comprehensive tests with complete traditional + AI factors:
```bash
python test_complete_methodologies.py
```

Test API endpoints:
```bash
# Start the API first
python app.py

# In another terminal
python test_examples.py
```

## Factor Scaling Guidelines

### Technical and Environmental Factors (0-5 scale)
- **0**: Not present / No influence
- **1**: Minimal influence
- **2**: Low influence  
- **3**: Average influence
- **4**: High influence
- **5**: Very high influence / Critical

### Effort Multipliers (COCOMO-AI)
- **< 1.0**: Factor reduces effort (positive influence)
- **= 1.0**: No impact on effort
- **> 1.0**: Factor increases effort (negative influence)
- **Range**: Typically 0.70 - 1.65 based on empirical data

### Integration Levels
Choose based on how AI is integrated in your project:
- **Level 1**: AI assists developers (GitHub Copilot, ChatGPT for coding)
- **Level 2**: AI automates processes (automated testing, CI/CD with AI)
- **Level 3**: AI is part of architecture (recommendation systems, AI microservices)
- **Level 4**: AI-first applications (conversational AI, LLM-based products)

## Validation and Accuracy

This implementation is based on empirical research extending traditional software estimation methodologies with AI-specific factors. The methodologies have been validated through:

- Literature review of traditional estimation accuracy
- Analysis of AI project characteristics
- Expert evaluation of AI-specific factors
- Empirical validation on real AI projects

For academic reference, see the accompanying research paper: "AI-Enhanced Software Effort Estimation: Extending Traditional Methodologies for the AI Era"

## Contributing

This implementation is part of ongoing research in AI-enhanced software engineering. Contributions, validations, and empirical studies using these methodologies are welcome.

## License

This implementation is provided for research and educational purposes. Please cite the accompanying research paper when using these methodologies in academic work.

### Testing

Run comprehensive tests with complete traditional + AI factors:
```bash
python test_complete_methodologies.py
```

Test API endpoints:
```bash
# Start the API first
python app.py

# In another terminal
python test_examples.py
```

## Factor Scaling Guidelines

### Technical and Environmental Factors (0-5 scale)
- **0**: Not present / No influence
- **1**: Minimal influence
- **2**: Low influence  
- **3**: Average influence
- **4**: High influence
- **5**: Very high influence / Critical

### Effort Multipliers (COCOMO-AI)
- **< 1.0**: Factor reduces effort (positive influence)
- **= 1.0**: No impact on effort
- **> 1.0**: Factor increases effort (negative influence)
- **Range**: Typically 0.70 - 1.65 based on empirical data

### Integration Levels
Choose based on how AI is integrated in your project:
- **Level 1**: AI assists developers (GitHub Copilot, ChatGPT for coding)
- **Level 2**: AI automates processes (automated testing, CI/CD with AI)
- **Level 3**: AI is part of architecture (recommendation systems, AI microservices)
- **Level 4**: AI-first applications (conversational AI, LLM-based products)

## Validation and Accuracy

This implementation is based on empirical research extending traditional software estimation methodologies with AI-specific factors. The methodologies have been validated through:

- Literature review of traditional estimation accuracy
- Analysis of AI project characteristics
- Expert evaluation of AI-specific factors
- Empirical validation on real AI projects

For academic reference, see the accompanying research paper: "AI-Enhanced Software Effort Estimation: Extending Traditional Methodologies for the AI Era"

## Contributing

This implementation is part of ongoing research in AI-enhanced software engineering. Contributions, validations, and empirical studies using these methodologies are welcome.

## License

This implementation is provided for research and educational purposes. Please cite the accompanying research paper when using these methodologies in academic work.bash
# Install dependencies
pip install -r requirements.txt

# Run the API server
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### 1. UCP-AI Estimation
**POST** `/api/estimate/ucp-ai`

**Request Body:**
```json
{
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
}
```

### 2. COCOMO-AI Estimation
**POST** `/api/estimate/cocomo-ai`

**Request Body:**
```json
{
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
}
```

### 3. FP-AI Estimation
**POST** `/api/estimate/fp-ai`

**Request Body:**
```json
{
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
}
```

### Response Format
All endpoints return:
```json
{
  "success": true,
  "method": "UCP-AI|COCOMO-AI|FP-AI",
  "input_parameters": {...},
  "results": {
    "estimated_effort": 1250.5,
    "integration_level": 3,
    "methodology_specific_metrics": {...}
  }
}
```

## Integration Levels

| Level | Description | Typical IAF Range |
|-------|-------------|------------------|
| 1 | Development Assistance | 1.0 - 1.2 |
| 2 | Process Automation | 1.2 - 1.4 |
| 3 | Architectural Integration | 1.4 - 1.6 |
| 4 | LLM-Native Systems | 1.6 - 1.8 |

## Methodology Details

### UCP-AI Parameters
- **UUCW**: Unadjusted Use Case Weight
- **UAW**: Unadjusted Actor Weight
- **AI Technical Factors**: T14-T18 (scale 1-5)
- **AI Environmental Factors**: E9-E11 (scale 1-5)

### COCOMO-AI Parameters
- **Size KLOC**: Thousands of Lines of Code
- **AI Effort Multipliers**: RELY_AI, CPLX_AI, AIEX_AI, AICA_AI, AIRF_AI
- **AI Scale Factors**: PREC_AI, FLEX_AI, TEAM_AI (scale 1-5)

### FP-AI Parameters
- **Traditional FP**: Standard Function Points count
- **AI Functional Components**: Specific AI-related functionality counts
- **Complexity Weights**: Low/Average/High complexity multipliers

## License

MIT License - see LICENSE file for details.