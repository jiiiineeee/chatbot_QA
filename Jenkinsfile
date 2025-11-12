pipeline {
  agent any
  options { timestamps() }

  stages {
    stage('Checkout') {
      steps { checkout scm }
    }

    // (선택) .env 생성 단계는 유지해도 되지만, 테스트는 env로만 읽게 할 거라 없어도 됨
    stage('Prepare .env') {
      steps {
        withCredentials([
          string(credentialsId: 'QATRACK_USERNAME', variable: 'QUSER'),
          string(credentialsId: 'QATRACK_PASSWORD', variable: 'QPASS')
        ]) {
          sh '''
            printf "QATRACK_USERNAME=%s\nQATRACK_PASSWORD=%s\n" "$QUSER" "$QPASS" > .env
          '''
        }
      }
    }

    stage('Install') {
      steps {
        sh '''
          set -e
          apt-get update
          DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
            chromium chromium-driver fonts-liberation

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
            "PYTHONPATH=${WORKSPACE}",
            'CHROME_BIN=/usr/bin/chromium',
            'WEBDRIVER_CHROME_DRIVER=/usr/bin/chromedriver',
            // pytest 기본 옵션 주입(원하면)
            'PYTEST_ADDOPTS=--timeout=120 --maxfail=1 --durations=10 -vv -s'
          ]) {
            sh '''
              set +e
              . .venv/bin/activate

              # 1) .env를 실제 export (dotenv 안 써도 env로 다 읽힘)
              set -a
              [ -f .env ] && . ./.env
              set +a

              # 2) 디버그: 값 존재 여부만 확인 (값 자체는 출력 X)
              [ -z "$QATRACK_USERNAME" ] && echo "[ERR] QATRACK_USERNAME missing" && exit 2 || echo "[OK] QATRACK_USERNAME set"
              [ -z "$QATRACK_PASSWORD" ] && echo "[ERR] QATRACK_PASSWORD missing" && exit 2 || echo "[OK] QATRACK_PASSWORD set"

              # 3) xvfb로 GUI 세션 제공 (OAuth/팝업 안정화)
              command -v xvfb-run >/dev/null 2>&1 || apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends xvfb
              xvfb-run -a pytest \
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
