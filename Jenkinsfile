pipeline {
  agent { label 'powerful-agent' }
  options { timestamps() }
  tools {
    nodejs 'NodeJS-25'
  }
  environment {
    LHCI_TOKEN = credentials('lhci-build-token')
    LHCI_BUILD_CONTEXT__CURRENT_BRANCH = 'feature/seungki-cho'
  }

  stages {
    stage('Checkout') {
      steps { checkout scm }
    }

    // Secret File을 가져와 .env로 복사
    stage('Prepare .env') {
      steps {
        withCredentials([
          file(credentialsId: 'helpychat-env-file', variable: 'ENV_FILE_PATH')
        ]) {
          sh '''
            cp "$ENV_FILE_PATH" .env
            echo ".env file successfully copied to the root directory."
          '''
        }
      }
    }

    stage('Install') {
      steps {
        sh '''
          set -e
          export DEBIAN_FRONTEND=noninteractive
          python3 -m venv .venv
          . .venv/bin/activate
          pip install --upgrade pip
          pip install -r requirements.txt pytest-html pytest-timeout allure-pytest
          mkdir -p reports screenshots logs
        '''
      }
    }

    stage('Test') {
      steps {
        // 테스트 실패해도 파이프라인은 계속 진행
        catchError(buildResult: 'SUCCESS', stageResult: 'FAILURE') {
          sh '''
            set -e
            . .venv/bin/activate

            # mac 이라 xargs -r 말고 그냥 xargs
            if [ -f .env ]; then
              export $(grep -v '^#' .env | xargs)
            fi

            rm -rf allure-results
            mkdir -p reports allure-results

            pytest -vv --disable-warnings -r fE tests/test_newchat.py \
              --html=reports/pytest-report.html \
              --self-contained-html \
              --durations=0 \
              --alluredir=allure-results
          '''
        }
      }
    }

    stage('Lighthouse') {
      steps {
        sh '''
          mkdir -p lighthouse-report
          echo "===== Installing LHCI CLI ====="
          npm install -g @lhci/cli

          echo "===== Running Lighthouse CI ====="
          lhci autorun
        '''
      }
    }
  }

  post {
    always {
      // Allure 결과를 Jenkins 플러그인에 넘김
      allure([
        includeProperties: false,
        jdk: '',
        results: [[path: 'allure-results']]
      ])

      // 기존 HTML 리포트 발행
      publishHTML(target: [
        reportDir: 'reports',
        reportFiles: 'pytest-report.html',
        reportName: 'Pytest HTML Report',
        allowMissing: false,
        alwaysLinkToLastBuild: true,
        keepAll: true
      ])

      echo 'Publishing reports'
      junit testResults: 'reports/**/*.xml', allowEmptyResults: true
      archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**',
                       fingerprint: true,
                       allowEmptyArchive: true
    }
  }
}
