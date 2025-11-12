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
QATRACK_PASSWORD='''"$PASS"'''
EOF
          '''.replace("'''\"$PASS\"'''","'''\"$QPASS\"'''") // (설명용: 실제로는 위 줄처럼 작성)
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
          pip install -r requirements.txt pytest pytest-html
          mkdir -p reports screenshots logs
        '''
      }
    }

    stage('Test') {
      steps {
        sh '''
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
        archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**', fingerprint: true, allowEmptyArchive: true
      }
    }
  }
}
