"""
Vehicle Insurance Fraud Detection System
Main application entry point
"""
from api.main import create_app
from config.settings import API_HOST, API_PORT, DEBUG
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

if __name__ == '__main__':
    logger.info("Starting Vehicle Insurance Fraud Detection System")
    app = create_app()
    logger.info(f"API server running at http://{API_HOST}:{API_PORT}")
    logger.info(f"Open frontend/index.html in your browser to access the UI")
    app.run(host=API_HOST, port=API_PORT, debug=DEBUG)