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
          sh '''
cat > .env <<'EOF'
QATRACK_USERNAME='''"$QUSER"'''
QATRACK_PASSWORD='''"$QPASS"'''
EOF
'''
        }
      }
    }

    stage('Install') {
      steps {
        sh '''
set -e
python3 -m venv .venv
. .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt pytest pytest-html python-dotenv
mkdir -p reports screenshots logs
'''
      }
    }

    stage('Test') {
      steps {
        sh '''
# 실패해도 리포트 수집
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
        script {
          if (fileExists('reports/junit.xml')) {
            junit testResults: 'reports/**/*.xml', allowEmptyResults: true
          } else {
            echo 'No tests executed — skipping JUnit publishing.'
          }
        }
        archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**',
                          fingerprint: true, allowEmptyArchive: true
      }
    }
  }
}
