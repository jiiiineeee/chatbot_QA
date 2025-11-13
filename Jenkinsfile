pipeline {
    agent any
    options { timestamps() }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Test') {
            agent {
                docker {
                    image 'python:3.10'
                    args '-u root'
                }
            }
            steps {
                sh '''
                    python3 --version
                    pip3 --version

                    pip install --upgrade pip
                    pip install -r requirements.txt

                    mkdir -p reports

                    pytest --html=reports/report.html --self-contained-html
                '''
            }
        }

        stage('Report') {
            steps {
                archiveArtifacts artifacts: 'reports/**', fingerprint: true
            }
        }
    }
}
