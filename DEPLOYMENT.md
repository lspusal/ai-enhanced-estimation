# Deployment Instructions

## Quick Local Deployment

### Option 1: Direct Python Execution
```bash
# Clone or download the repository
cd ai-enhanced-estimation

# Run the setup script (recommended)
./setup_and_test.sh
```

### Option 2: Manual Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Start the API
python app.py

# Test in another terminal
python test_examples.py
```

## Docker Deployment

### Build and Run
```bash
# Build Docker image
docker build -t ai-estimation-api .

# Run container
docker run -p 5000:5000 ai-estimation-api

# Access API at http://localhost:5000
```

### Docker Compose (Optional)
Create `docker-compose.yml`:
```yaml
version: '3.8'
services:
  ai-estimation-api:
    build: .
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
```

Run: `docker-compose up`

## Cloud Deployment

### Heroku
```bash
# Install Heroku CLI and login
heroku create your-app-name
git push heroku main
```

Add `Procfile`:
```
web: python app.py
```

### AWS Lambda (Serverless)
1. Install `zappa`: `pip install zappa`
2. Configure `zappa_settings.json`
3. Deploy: `zappa deploy production`

### Google Cloud Run
```bash
# Build and push to GCR
gcloud builds submit --tag gcr.io/PROJECT_ID/ai-estimation-api

# Deploy to Cloud Run  
gcloud run deploy --image gcr.io/PROJECT_ID/ai-estimation-api --platform managed
```

## API Usage Examples

### cURL Testing
```bash
# Health check
curl http://localhost:5000/

# UCP-AI estimation
curl -X POST http://localhost:5000/api/estimate/ucp-ai \
  -H "Content-Type: application/json" \
  -d @examples/ucp_example.json
```

### Python Integration
```python
import requests

# Simple estimation request
response = requests.post('http://localhost:5000/api/estimate/ucp-ai', json={
    "uucw": 150, "uaw": 25,
    "ai_technical_factors": {"t14_llm_integration": 4, ...},
    "ai_environmental_factors": {"e9_ai_team_experience": 3, ...},
    "integration_level": 3
})

result = response.json()
estimated_effort = result['results']['estimated_effort']
```

### JavaScript/Node.js Integration
```javascript
const axios = require('axios');

async function estimateEffort() {
    const response = await axios.post('http://localhost:5000/api/estimate/cocomo-ai', {
        size_kloc: 50,
        ai_effort_multipliers: {rely_ai: 1.15, cplx_ai: 1.30, ...},
        ai_scale_factors: {prec_ai: 4, flex_ai: 3, team_ai: 4},
        integration_level: 2
    });
    
    return response.data.results.estimated_effort;
}
```

## Production Considerations

### Security
- Add API authentication (JWT, API keys)
- Enable HTTPS/TLS encryption
- Implement rate limiting
- Add input validation and sanitization

### Monitoring
- Log all API requests and responses
- Monitor response times and error rates
- Set up health check endpoints
- Implement alerting for failures

### Scaling
- Use load balancer for multiple instances
- Consider caching for frequently used parameters
- Implement database for storing estimation history
- Add async processing for complex calculations

### Configuration
Create `.env` file for production:
```env
FLASK_ENV=production
SECRET_KEY=your-secret-key
API_RATE_LIMIT=1000
LOG_LEVEL=INFO
```

## Testing

### Unit Tests
```bash
# Install test dependencies
pip install pytest pytest-cov

# Run tests
pytest test_api.py -v --cov=app
```

### Load Testing
```bash
# Install Apache Bench
# Test API performance
ab -n 1000 -c 10 -H "Content-Type: application/json" \
   -p test_data.json http://localhost:5000/api/estimate/ucp-ai
```

### Integration Tests
```bash
# Run comprehensive integration tests
python test_examples.py

# Check all endpoints are responding
curl -f http://localhost:5000/ && echo "API is healthy"
```

## Maintenance

### Updates
1. Update algorithm parameters based on new research
2. Add new estimation methodologies as needed
3. Calibrate factors with actual project data
4. Update documentation and examples

### Backup
- Export estimation configurations
- Backup calculation parameters
- Store historical calibration data
- Document custom modifications

## Troubleshooting

### Common Issues
1. **Port already in use**: Change port in `app.py` or kill existing process
2. **Import errors**: Ensure all dependencies installed via `requirements.txt`
3. **JSON errors**: Validate request format against API documentation
4. **Calculation errors**: Check parameter ranges and data types

### Debug Mode
```bash
# Run in debug mode for detailed error messages
FLASK_DEBUG=1 python app.py
```

### Logs
```bash
# Check application logs
tail -f app.log

# Docker logs
docker logs container_name
```