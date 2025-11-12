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
              apt-get update
              DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
                chromium chromium-driver fonts-liberation

              python3 -m venv .venv
              . .venv/bin/activate
              pip install --upgrade pip
              pip install -r requirements.txt pytest-html python-dotenv pytest-timeout

              rm -rf /var/lib/apt/lists/*
              mkdir -p reports screenshots logs
            '''
          }
        }

        stage('Test') {
          steps {
            sh '''
              set +e
              . .venv/bin/activate

              pytest -vv -s -k "smoke or sanity" \
                --timeout=90 \
                --maxfail=1 \
                --durations=10 \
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
