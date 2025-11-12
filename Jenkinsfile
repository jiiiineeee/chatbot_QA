pipeline {
  agent any

  options {
    timestamps()
    ansiColor('xterm')
  }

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
          PY=/opt/homebrew/bin/python3.14
          echo "Using Python: $PY"
          "$PY" -m venv .venv
          . .venv/bin/activate
          python -m pip install --upgrade pip
          pip install -r requirements.txt pytest-html
          mkdir -p reports
        '''
      }
    }

    stage('Test') {
      steps {
        withCredentials([
          string(credentialsId: 'QATRACK_USERNAME',    variable: 'LOGIN_EMAIL'),
          string(credentialsId: 'QATRACK_PASSWORD', variable: 'LOGIN_PASSWORD')
        ]) {
          sh '''
            set -e
            . .venv/bin/activate

            # 환경 변수 .env 파일 생성
            cat > .env <<EOF
QATRACK_USERNAME=$LOGIN_EMAIL
QATRACK_PASSWORD=$LOGIN_PASSWORD
EOF

            echo "[DEBUG] pytest version:"
            pytest --version -q || true

            # JUnit + HTML 리포트 생성
            pytest -vv -r a \
              -o junit_family=xunit2 \
              --junitxml=reports/junit.xml \
              --html=reports/report.html --self-contained-html

            echo "[DEBUG] after pytest:"
            ls -al reports || true

            # junit.xml 없으면 더미 파일 생성
            [ -f reports/junit.xml ] || printf '<testsuite name="empty" tests="0" failures="0" errors="0" skipped="0"/>\n' > reports/junit.xml
          '''
        }
      }
    }

    stage('Report') {
      steps {
        sh '''
          echo "[DEBUG] list reports:"
          ls -al reports || true
          echo "[DEBUG] probe htmlcov (optional):"
          ls -al htmlcov || true
        '''
        junit testResults: 'reports/**/*.xml', allowEmptyResults: false
        archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**, htmlcov/**', fingerprint: true
        // publishHTML([reportDir: 'reports', reportFiles: 'report.html', reportName: 'Pytest Report'])
      }
    }
  }
}
