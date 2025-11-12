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
            // 로그인 값(여러 키로 주입)
            'QATRACK_USERNAME=${QUSER}',
            'QATRACK_PASSWORD=${QPASS}',
            'EMAIL=${QUSER}',
            'PASSWORD=${QPASS}',

            // 드라이버/임포트/타겟 URL
            "PYTHONPATH=${WORKSPACE}",
            'CHROME_BIN=/usr/bin/chromium',
            'WEBDRIVER_CHROME_DRIVER=/usr/bin/chromedriver',
            'BASE_URL=https://qaproject.elice.io/ai-helpy-chat'
          ]) {
            sh '''
              set +e
              . .venv/bin/activate
              mkdir -p screenshots reports

              # 1) 도달 여부/최종 URL
              echo "[CHECK] reachability:"
              curl -s -L -o /dev/null -w "HTTP=%{http_code} URL=%{url_effective}\\n" "$BASE_URL" || true

              # 2) 브라우저 없이 캡처(렌더 여유)
              chromium --headless=new --no-sandbox --disable-dev-shm-usage \
                --window-size=1920,1080 \
                --virtual-time-budget=8000 --run-all-compositor-stages-before-draw \
                --screenshot=screenshots/01_home.png "$BASE_URL" || true

              # 3) Selenium 스모크(최종 URL/타이틀 + 스샷/DOM)
              python - <<'PY'
    import os, time
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    o = webdriver.ChromeOptions()
    o.add_argument("--no-sandbox"); o.add_argument("--disable-dev-shm-usage")
    o.add_argument("--window-size=1920,1080"); o.binary_location = "/usr/bin/chromium"
    d = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=o)
    d.get(os.getenv("BASE_URL")); time.sleep(2)
    print("SMOKE URL:", d.current_url); print("TITLE:", d.title)
    d.save_screenshot("screenshots/02_smoke.png")
    open("reports/02_smoke.html","w",encoding="utf-8").write(d.page_source)
    d.quit()
    PY

              # 4) 실제 테스트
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
