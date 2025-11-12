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
            // ✅ 로그인 함수가 os.getenv로 읽을 수 있게 환경변수 주입
            'QATRACK_USERNAME=${QUSER}',
            'QATRACK_PASSWORD=${QPASS}',
            // ✅ src 임포트 실패 방지
            "PYTHONPATH=${WORKSPACE}"
          ]) {
            sh '''
              set +e
              . .venv/bin/activate

              # 디버깅용으로 값 존재 여부만 체크(값 자체는 출력 안 함)
              [ -z "$QATRACK_USERNAME" ] && echo "[ERR] QATRACK_USERNAME missing" && exit 2 || echo "[OK] QATRACK_USERNAME set"
              [ -z "$QATRACK_PASSWORD" ] && echo "[ERR] QATRACK_PASSWORD missing" && exit 2 || echo "[OK] QATRACK_PASSWORD set"

              # 크로미움/드라이버 경로 지정 (Selenium Manager 우회)
              export CHROME_BIN=/usr/bin/chromium
              export WEBDRIVER_CHROME_DRIVER=/usr/bin/chromedriver

              # 테스트 실행 옵션: 로그 노출, 타임아웃, 리포트
              pytest -vv -s \
                --timeout=90 --maxfail=1 --durations=10 \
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
