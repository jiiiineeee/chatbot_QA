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
          pip install -r requirements.txt pytest-html python-dotenv webdriver-manager

          # ✅ 리눅스일 때 chromium 없으면 설치 (있으면 그냥 넘어감)
          if [ "$(uname | tr '[:upper:]' '[:lower:]')" = "linux" ]; then
            command -v chromium-browser >/dev/null 2>&1 || sudo apt-get update
            command -v chromium-browser >/dev/null 2>&1 || sudo apt-get install -y chromium-browser
          fi

          mkdir -p reports screenshots logs
        '''
      }
    }

    stage('Test') {
      steps {
        sh '''
          export WDM_ARCH=arm64
          set -e
          . .venv/bin/activate

          # ✅ ARM용 드라이버 받도록 힌트
          export WDM_ARCH=arm64

          pytest -vv -r a \
            -o junit_family=xunit2 \
            --junitxml=reports/junit.xml \
            --html=reports/report.html --self-contained-html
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
