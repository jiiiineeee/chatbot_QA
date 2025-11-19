pipeline {
  agent { label 'powerful-agent' }
  options { timestamps() }
  tools {
    nodejs 'NodeJS-25'
  }
  environment {
    LHCI_TOKEN = credentials('lhci-build-token')
    LHCI_BUILD_CONTEXT__CURRENT_BRANCH = 'feature/seungki-cho'
    PYTHONIOENCODING = 'utf-8'
    LANG = 'ko_KR.UTF-8'
    LANGUAGE = 'ko_KR:ko'
    LC_ALL = 'ko_KR.UTF-8'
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
          script {
            if (isUnix()) {
              sh '''
                cp "$ENV_FILE_PATH" .env
                echo ".env file successfully copied to the root directory."
              '''
            } else {
              bat '''
                copy "%ENV_FILE_PATH%" .env /Y
                echo .env file successfully copied to the root directory.
              '''
            }
          }
        }
      }
    }

    stage('Install') {
      steps {
        script {
          if (isUnix()) {
            sh '''
              set -e
              python3 -m venv .venv
              . .venv/bin/activate
              pip install --upgrade pip
              pip install -r requirements.txt
              mkdir -p reports screenshots logs
            '''
          } else {
            bat '''
              python -m venv .venv
              call .venv\\Scripts\\activate
              pip install --upgrade pip
              pip install -r requirements.txt
              if not exist reports mkdir reports
              if not exist screenshots mkdir screenshots
              if not exist logs mkdir logs
            '''
          }
        }
      }
    }

    stage('Test') {
      steps {
        // 테스트 실패해도 파이프라인은 계속 진행
        catchError(buildResult: 'SUCCESS', stageResult: 'FAILURE') {
          script {
            if (isUnix()) {
              sh '''
                set -e
                . .venv/bin/activate
                export RUN_ENV=jenkins

                if [ -f .env ]; then
                  export $(grep -v '^#' .env | xargs)
                fi

                rm -rf allure-results
                mkdir -p reports allure-results

                pytest -vv --disable-warnings -r fE tests/test_history.py \
                  --html=reports/pytest-report.html \
                  --self-contained-html \
                  --durations=0 \
                  --alluredir=allure-results \
                  --junitxml=reports/results.xml \
                  -n 5
              '''
            } else {
              bat '''
                call .venv\\Scripts\\activate
                set RUN_ENV=jenkins

                if exist .env (
                  for /f "usebackq tokens=1* delims==" %%A in (".env") do (
                    if NOT "%%A"=="" if NOT "%%A"=="#" set %%A=%%B
                  )
                )

                if exist allure-results rmdir /S /Q allure-results
                if not exist reports mkdir reports
                if not exist allure-results mkdir allure-results

                pytest -vv --disable-warnings -r fE tests ^
                  --html=reports\\pytest-report.html ^
                  --self-contained-html ^
                  --durations=0 ^
                  --alluredir=allure-results
              '''
            }
          }
        }
      }
    }

    stage('Lighthouse') {
      steps {
        script {
          if (isUnix()) {
//             sh '''
//               mkdir -p lighthouse-report
//               echo "===== Installing LHCI CLI ====="
//               npm install -g @lhci/cli
//
//               echo "===== Running Lighthouse CI ====="
//               lhci autorun
//             '''
          } else {
            bat '''
              if not exist lighthouse-report mkdir lighthouse-report
              echo ===== Installing LHCI CLI =====
              npm install -g @lhci/cli

              echo ===== Running Lighthouse CI =====
              lhci autorun
            '''
          }
        }
      }
    }
  }

  post {
    always {
      allure([
        includeProperties: false,
        jdk: '',
        results: [[path: 'allure-results']]
      ])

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
