pipeline {
    agent {
        docker {
            image 'python:3.10'
        }
    }
    options { timestamps() }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install') {
            steps {
                sh '''
                    set -e
                    python3 --version

                    python3 -m venv .venv
                    . .venv/bin/activate

                    python -m pip install --upgrade pip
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
                echo "Archiving reports..."
                archiveArtifacts artifacts: 'reports/**', fingerprint: true, allowEmptyArchive: true
            }
        }
    }
}
