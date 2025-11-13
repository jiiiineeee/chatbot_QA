pipeline {
    agent any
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

                    PY=$(which python3)
                    echo "Using Python: $PY"

                    $PY -m venv .venv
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
