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

                # ✅ 로그인 확인만 먼저 (스크린샷 저장)
                xvfb-run -a python - <<'PY'
      import os, time, sys
      from selenium import webdriver
      from selenium.webdriver.chrome.service import Service
      opts = webdriver.ChromeOptions()
      opts.add_argument("--no-sandbox")
      opts.add_argument("--disable-dev-shm-usage")
      opts.add_argument("--window-size=1920,1080")
      opts.binary_location = "/usr/bin/chromium"
      drv = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=opts)
      base = os.getenv("BASE_URL")
      print("[INFO] Base URL:", base)
      drv.get(base)
      time.sleep(2)
      drv.save_screenshot("screenshots/01_home.png")
      print("[INFO] URL after open:", drv.current_url)
      drv.quit()
      PY

                # ✅ 실제 테스트 실행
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
