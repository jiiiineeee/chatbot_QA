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
            // 크리덴셜 여러 키로 주입 (코드 어떤 변수명을 쓰든 대비)
            'QATRACK_USERNAME=${QUSER}',
            'QATRACK_PASSWORD=${QPASS}',
            'EMAIL=${QUSER}',
            'USERNAME=${QUSER}',
            'USER=${QUSER}',
            'PASSWORD=${QPASS}',

            // 드라이버/임포트
            "PYTHONPATH=${WORKSPACE}",
            'CHROME_BIN=/usr/bin/chromium',
            'WEBDRIVER_CHROME_DRIVER=/usr/bin/chromedriver',

            // Pytest 공통 옵션(로그 자세히, 타임아웃)
            'PYTEST_ADDOPTS=--timeout=120 --maxfail=1 --durations=10 -vv -s --full-trace --capture=tee-sys',

            // 서비스 URL 필요 시 수정
            'BASE_URL=https://qaproject.elice.io/ai-helpy-chat'
          ]) {
            sh '''
              set +e
              . .venv/bin/activate

              # .env 있으면 환경변수로 올리기
              set -a; [ -f .env ] && . ./.env; set +a
              [ -z "$QATRACK_USERNAME" ] && echo "[ERR] QATRACK_USERNAME missing" && exit 2 || echo "[OK] QATRACK_USERNAME set"
              [ -z "$QATRACK_PASSWORD" ] && echo "[ERR] QATRACK_PASSWORD missing" && exit 2 || echo "[OK] QATRACK_PASSWORD set"

              # 서비스 접근 체크(빠른 실패)
              echo "[CHECK] curl -I $BASE_URL"
              curl -I -L --max-redirs 5 --retry 3 --retry-delay 2 "$BASE_URL" || { echo "[ERR] app not reachable"; exit 2; }

              # 테스트 실행 (가상 디스플레이)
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

  post {
    always {
      echo 'Publishing reports'
      junit testResults: 'reports/**/*.xml', allowEmptyResults: true
      archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**',
                        fingerprint: true, allowEmptyArchive: true
    }
  }
}
