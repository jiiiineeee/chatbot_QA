pipeline {
  agent any
  options { timestamps() skipStagesAfterUnstable()}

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
          set -euo pipefail   # << 추가
          . .venv/bin/activate

          echo "[DEBUG] pytest version:"
          pytest --version -q || true

          # 실패 시 즉시 종료를 더 확실히
          pytest -vv -rA \
            -o junit_family=xunit2 \
            --junitxml=reports/junit.xml \
            --html=reports/report.html --self-contained-html

          echo "[DEBUG] after pytest:"
          ls -al reports || true

          [ -f reports/junit.xml ] || printf '<testsuite name="empty" tests="0" failures="0" errors="0" skipped="0"/>\n' > reports/junit.xml
        '''
      }
    }

    stage('Report') {
      steps {
        echo 'Publishing reports (if any)'
        script {
          // junit 요약 받아서 실패/에러 있으면 명시적으로 실패 처리
          def summary = junit testResults: 'reports/**/*.xml', allowEmptyResults: false
          if ((summary?.failCount ?: 0) > 0 || (summary?.errorCount ?: 0) > 0) {
            error "Tests failed: ${summary.failCount} failed, ${summary.errorCount} errors"
          }
        }
        archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**',
                          fingerprint: true, allowEmptyArchive: true
      }
    }
  }
}
