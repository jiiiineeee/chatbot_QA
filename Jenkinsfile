pipeline {
    agent any
    options { timestamps() }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                bat """
                python --version
                pip --version

                python -m venv .venv
                .venv\\Scripts\\activate

                pip install --upgrade pip
                pip install -r requirements.txt pytest pytest-html
                """
            }
        }

        stage('Test') {
            steps {
                bat """
                .venv\\Scripts\\activate

                mkdir reports
                pytest --html=reports/report.html --self-contained-html
                """
            }
        }

        stage('Report') {
            steps {
                archiveArtifacts artifacts: 'reports/**', fingerprint: true, allowEmptyArchive: true
            }
        }
    }
}
