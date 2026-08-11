from setuptools import setup, find_packages

setup(
    name="vehicle_fraud_detection",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "Flask==2.0.1",
        "Flask-RESTful==0.3.9",
        "Flask-SQLAlchemy==2.5.1",
        "Flask-Migrate==3.1.0",
        "Flask-Cors==3.0.10",
        "SQLAlchemy==1.4.23",
        "psycopg2-binary==2.9.1",
        "requests==2.26.0",
        "python-dotenv==0.19.0",
        "pandas==1.3.3",
        "scikit-learn==0.24.2",
        "numpy==1.21.2",
        "kafka-python==2.0.2",
        "pyyaml==6.0",
    ],
    python_requires=">=3.8",
)