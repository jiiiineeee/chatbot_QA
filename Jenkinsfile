pipeline {
  agent any
  options { timestamps() }

  stages {
    stage('Checkout') {
      steps { checkout scm }
    }

    stage('Install') {
      steps {
        sh '''
          set -e
          apt-get update
          DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
            chromium chromium-driver fonts-liberation xvfb xauth curl

          python3 -m venv .venv
          . .venv/bin/activate
          pip install --upgrade pip
          pip install -r requirements.txt pytest-html pytest-timeout

          rm -rf /var/lib/apt/lists/*
          mkdir -p reports screenshots logs
        '''
      }
    }

      stage('Test') {
        steps {
          withCredentials([
            string(credentialsId: 'QATRACK_USERNAME', variable: 'QUSER'),
            string(credentialsId: 'QATRACK_PASSWORD', variable: 'QPASS')
          ]) {
            withEnv([
              'QATRACK_USERNAME=${QUSER}',
              'QATRACK_PASSWORD=${QPASS}',
              'EMAIL=${QUSER}',
              'PASSWORD=${QPASS}',
              "PYTHONPATH=${WORKSPACE}",
              'CHROME_BIN=/usr/bin/chromium',
              'WEBDRIVER_CHROME_DRIVER=/usr/bin/chromedriver',
              'BASE_URL=https://qaproject.elice.io/ai-helpy-chat'
            ]) {
              sh '''
                set +e
                . .venv/bin/activate
                mkdir -p screenshots reports

                # (A) 접속/리다이렉트 상태만 먼저 찍어두기
                echo "[CHECK] reachability:"
                curl -s -L -o /dev/null -w "HTTP=%{http_code} URL=%{url_effective}\n" "$BASE_URL" || true

                # (B) 브라우저 없이 페이지 캡처(무조건 파일 남김)
                chromium --headless=new --no-sandbox --disable-dev-shm-usage \
                  --window-size=1920,1080 \
                  --screenshot=screenshots/01_home.png "$BASE_URL" || true

                # (C) 실제 테스트 실행
                xvfb-run -a -s "-screen 0 1920x1080x24" \
                  pytest -vv -s \
                    --junitxml=reports/junit.xml \
                    --html=reports/report.html --self-contained-html

                EXIT_CODE=$?
                set -e
                exit $EXIT_CODE
              '''
            }
          }
        }
      }


  }

  post {
    always {
      echo 'Publishing reports'
      junit testResults: 'reports/**/*.xml', allowEmptyResults: true
      archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**',
                        fingerprint: true, allowEmptyArchive: true
    }
  }
}
