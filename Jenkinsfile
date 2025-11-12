pipeline {
  agent any
  options { timestamps() }

  stages {
    stage('Checkout') {
      steps { checkout scm }
    }

    // (선택) .env 생성 단계는 유지해도 되지만, 테스트는 env로만 읽게 할 거라 없어도 됨
    // stage('Prepare .env') {
    //   steps {
    //     withCredentials([
    //       string(credentialsId: 'QATRACK_USERNAME', variable: 'QUSER'),
    //       string(credentialsId: 'QATRACK_PASSWORD', variable: 'QPASS')
    //     ]) {
    //       sh '''
    //         printf "QATRACK_USERNAME=%s\nQATRACK_PASSWORD=%s\n" "$QUSER" "$QPASS" > .env
    //       '''
    //     }
    //   }
    // }

    stage('Install') {
      steps {
        sh '''
          set -e
          apt-get update
          DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
            chromium chromium-driver fonts-liberation xvfb xauth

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
            'QATRACK_USERNAME=${QUSER}', 'QATRACK_PASSWORD=${QPASS}',
            'EMAIL=${QUSER}', 'USERNAME=${QUSER}', 'USER=${QUSER}', 'PASSWORD=${QPASS}',
            "PYTHONPATH=${WORKSPACE}",
            'CHROME_BIN=/usr/bin/chromium', 'WEBDRIVER_CHROME_DRIVER=/usr/bin/chromedriver',
            'PYTEST_ADDOPTS=--timeout=120 --maxfail=1 --durations=10 -vv -s --full-trace --capture=tee-sys',
            'BASE_URL=https://qatrack.elice.io/ai-helpy-chat'
          ]) {
            sh '''
              set +e
              . .venv/bin/activate
              set -a; [ -f .env ] && . ./.env; set +a

              # 1) 로그인 스모크(실패 시 스크린샷 남기고 exit 7)
              python - <<'PY'
    # (위 스모크 파이썬 블록 그대로)
    PY

              # 2) 실제 테스트 실행 (가상 디스플레이)
              xvfb-run -a -s "-screen 0 1920x1080x24" \
                pytest \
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

  // ✅ 실패해도 항상 리포트/스크린샷 수집
  post {
    always {
      echo 'Publishing reports'
      junit testResults: 'reports/**/*.xml', allowEmptyResults: true
      archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**',
                        fingerprint: true, allowEmptyArchive: true
    }
  }
}
