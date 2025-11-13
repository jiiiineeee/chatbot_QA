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
            steps {
                sh '''
                    apt-get update
                    apt-get install -y python3 python3-pip

                    python3 --version
                    pip3 --version

                    pip3 install --upgrade pip
                    pip3 install -r requirements.txt

                    mkdir -p reports

                    python3 -m pytest --html=reports/report.html --self-contained-html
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
