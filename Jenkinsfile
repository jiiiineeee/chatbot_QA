pipeline {
    agent any
    options { timestamps() }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Prepare .env') {
            steps {
                withCredentials([
                    string(credentialsId: 'QATRACK_USERNAME', variable: 'QUSER'),
                    string(credentialsId: 'QATRACK_PASSWORD', variable: 'QPASS')
                ]) {
                    script {
                        writeFile file: '.env',
                                  text: "QATRACK_USERNAME=${QUSER}\nQATRACK_PASSWORD=${QPASS}\n"
                    }
                }
            }
        }

        stage('Install') {
            steps {
                sh '''
                    set -e

                    # 1) 시스템 패키지: chromium & chromedriver (ARM64용)
                    apt-get update
                    DEBIAN_FRONTEND=noninteractive apt-get install -y chromium chromium-driver fonts-liberation
                    # (참고) chromium: /usr/bin/chromium , chromedriver: /usr/bin/chromedriver

                    # 2) 가상환경 & 파이썬 패키지
                    python3 -m venv .venv
                    . .venv/bin/activate

                    pip install --upgrade pip
                    pip install -r requirements.txt pytest-html python-dotenv

                    mkdir -p reports screenshots logs
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    # 테스트 실패하더라도 리포트 수집 위해 종료 코드 무시
                    set +e
                    . .venv/bin/activate

                    pytest -q \
                      --junitxml=reports/junit.xml \
                      --html=reports/report.html --self-contained-html

                    EXIT_CODE=$?
                    set -e
                    exit $EXIT_CODE
                '''
            }
        }

        stage('Report') {
            steps {
                echo 'Publishing reports (if any)'
                junit testResults: 'reports/**/*.xml', allowEmptyResults: true
                archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**',
                                  fingerprint: true, allowEmptyArchive: true
            }
        }
    }
}
