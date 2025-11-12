pipeline {
    agent any
    options { timestamps() }

    stages {
        stage('Checkout') {
            steps { checkout scm }
        }

        stage('Prepare .env') {
            steps {
                withCredentials([
                    string(credentialsId: 'QATRACK_USERNAME', variable: 'QUSER'),
                    string(credentialsId: 'QATRACK_PASSWORD', variable: 'QPASS')
                ]) {
                    script {
                        writeFile file: '.env', text: "QATRACK_USERNAME=${QUSER}\nQATRACK_PASSWORD=${QPASS}\n"
                    }
                }
            }
        }

        stage('Install') {
            steps {
                sh 'set -e; python3 -m venv .venv; . .venv/bin/activate; pip install --upgrade pip; pip install -r requirements.txt pytest pytest-html python-dotenv; mkdir -p reports screenshots logs'
            }
        }

        stage('Test') {
            steps {
                sh 'set +e; . .venv/bin/activate; pytest -q --junitxml=reports/junit.xml --html=reports/report.html --self-contained-html; EXIT_CODE=$?; set -e; exit $EXIT_CODE'
            }
        }

        stage('Report') {
            steps {
                junit testResults: 'reports/**/*.xml', allowEmptyResults: true
                archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**', fingerprint: true, allowEmptyArchive: true
            }
        }
    }
}
