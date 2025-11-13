pipeline {
    agent any
    options { timestamps() }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Python & Dependencies') {
            steps {
                sh '''
                    set -e

                    apt-get update
                    apt-get install -y python3 python3-venv python3-pip

                    python3 -m venv .venv
                    . .venv/bin/activate

                    pip install --upgrade pip
                    pip install -r requirements.txt pytest pytest-html
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    set -e
                    . .venv/bin/activate

                    mkdir -p reports
                    pytest --html=reports/report.html --self-contained-html
                '''
            }
        }

        stage('Report') {
            steps {
                archiveArtifacts artifacts: 'reports/**', fingerprint: true, allowEmptyArchive: true
            }
        }
    }
}
