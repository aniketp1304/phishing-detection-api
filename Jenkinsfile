pipeline {
    agent any
    stages {
        stage('Clone Repository') {
            steps {
                echo 'Cloning repository...'
                checkout scm
            }
        }
        stage('Install Dependencies') {
            steps {
                echo 'Installing dependencies...'
                sh 'pip3 install -r requirements.txt || true'
            }
        }
        stage('Run Tests') {
            steps {
                echo 'Running tests...'
                sh 'python3 -c "from lib.predictor import predict_url; assert predict_url(\'http://paypal-login.verify.com\') == \'phishing\'; print(\'Test passed\')"'
            }
        }
        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image...'
                sh 'docker build -t phishing-detection-api:latest .'
            }
        }
        stage('Deploy Container') {
            steps {
                echo 'Deploying...'
                sh 'docker stop phishing-api || true'
                sh 'docker rm phishing-api || true'
                sh 'docker run -d --name phishing-api -p 5000:5000 phishing-detection-api:latest'
                echo 'Deployed successfully!'
            }
        }
    }
    post {
        success { echo 'Pipeline completed successfully!' }
        failure { echo 'Pipeline failed. Check logs.' }
    }
}
