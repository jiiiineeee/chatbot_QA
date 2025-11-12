pipeline {
  agent any

  options {
    timestamps()
    skipDefaultCheckout(true)   // A안: 기본 체크아웃 끄고 아래 stage에서 명시적으로 체크아웃
  }

  stages {

    stage('Checkout') {
      steps {
        // 프로젝트 SCM과 같은 저장소라면 이 한 줄이면 충분
        checkout scm
      }
    }

    stage('Install') {
      steps {
        ansiColor('xterm') {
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
    }

    stage('Test') {
      steps {
        withCredentials([
          string(credentialsId: 'QATRACK_USERNAME', variable: 'LOGIN_EMAIL'),
          string(credentialsId: 'QATRACK_PASSWORD', variable: 'LOGIN_PASSWORD')
        ]) {
          ansiColor('xterm') {
            sh '''
              set -e
              . .venv/bin/activate

              # 코드가 기대하는 키로 .env 생성 (QATRACK_*)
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

              # junit 미생성 시 퍼블리시 보호용 빈 파일 생성
              [ -f reports/junit.xml ] || printf '<testsuite name="empty" tests="0" failures="0" errors="0" skipped="0"/>\n' > reports/junit.xml
            '''
          }
        }
      }
    }

    stage('Report') {
      steps {
        ansiColor('xterm') {
          sh '''
            echo "[DEBUG] list reports:"
            ls -al reports || true
          '''
          junit testResults: 'reports/**/*.xml', allowEmptyResults: false
          archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**, htmlcov/**', fingerprint: true
          // publishHTML([reportDir: 'reports', reportFiles: 'report.html', reportName: 'Pytest Report'])
        }
      }
    }
  }
}
