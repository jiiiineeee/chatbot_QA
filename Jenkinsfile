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
          set -e
          . .venv/bin/activate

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
