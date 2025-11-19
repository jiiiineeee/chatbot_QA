pipeline {
  agent { label 'powerful-agent' }
  options { timestamps() }
  tools {
    nodejs 'NodeJS-25'
  }
  environment {
    LHCI_TOKEN = credentials('lhci-build-token')
    LHCI_BUILD_CONTEXT__CURRENT_BRANCH = 'master'
    DISCORD_WEBHOOK_URL = credentials('discord_webhook_url_seungki-cho')
    PYTHONIOENCODING = 'utf-8'
    LANG = 'ko_KR.UTF-8'
    LANGUAGE = 'ko_KR:ko'
    LC_ALL = 'ko_KR.UTF-8'
  }

  stages {
    stage('Notify Build Start') {
      steps {
        script {
          def commitMessage = sh(returnStdout: true, script: 'git log -1 --pretty=%B').trim().replaceAll('"', '\\\\"').replaceAll("'", "\\\\'")
          def payload = """
          {
            "username": "Jenkins 알리미",
            "avatar_url": "https://www.jenkins.io/images/logos/jenkins/jenkins.png",
            "embeds": [{
              "title": "빌드 시작 :rocket:",
              "description": "**[${env.JOB_NAME} #${env.BUILD_NUMBER}](${env.BUILD_URL})** 빌드를 시작합니다.",
              "color": 8421504,
              "fields": [{"name": "최신 커밋", "value": "${commitMessage}", "inline": false}]
            }]
          }
          """
          sh "curl -X POST -H 'Content-Type: application/json' -d '${payload}' '${env.DISCORD_WEBHOOK_URL}'"
        }
      }
    }
    stage('Checkout') {
      steps { checkout scm }
    }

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

                pytest -vv --disable-warnings -r fE tests \
                  --ignore=tests/test_language.py \
                  --html=reports/pytest-report-main.html \
                  --self-contained-html \
                  --durations=0 \
                  --alluredir=allure-results \
                  --junitxml=reports/results-main.xml \
                  -n 5 || true

                pytest -vv --disable-warnings -r fE tests/test_language.py \
                  --html=reports/pytest-report-lang.html \
                  --self-contained-html \
                  --durations=0 \
                  --alluredir=allure-results \
                  --junitxml=reports/results-lang.xml \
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
                del reports\\*.xml /Q

                pytest -vv --disable-warnings -r fE tests ^
                  --ignore=tests/test_language.py ^
                  --html=reports\\pytest-report-main.html ^
                  --self-contained-html ^
                  --durations=0 ^
                  --alluredir=allure-results ^
                  --junitxml=reports\\results-main.xml ^
                  -n 5

                pytest -vv --disable-warnings -r fE tests/test_language.py ^
                  --html=reports\\pytest-report-lang.html ^
                  --self-contained-html ^
                  --durations=0 ^
                  --alluredir=allure-results ^
                  --junitxml=reports\\results-lang.xml ^
                  -n 5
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
              npm install -g @lhci/cli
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
        reportFiles: 'pytest-report-main.html, pytest-report-lang.html',
        reportName: 'Pytest HTML Report',
        allowMissing: true,
        alwaysLinkToLastBuild: true,
        keepAll: true
      ])

      echo 'Publishing reports'
      junit testResults: 'reports/*.xml', allowEmptyResults: true
      archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**',
                       fingerprint: true,
                       allowEmptyArchive: true
    }
    success {
      script {
        def commitMessage = sh(returnStdout: true, script: 'git log -1 --pretty=%B').trim().replaceAll('"', '\\\\"').replaceAll("'", "\\\\'")
        def payload = """
        {
          "username": "Jenkins 알리미",
          "avatar_url": "https://www.jenkins.io/images/logos/jenkins/jenkins.png",
          "embeds": [{
            "title": "빌드 성공 :white_check_mark:",
            "description": "**[${env.JOB_NAME} #${env.BUILD_NUMBER}](${env.BUILD_URL})** 빌드가 성공적으로 완료되었습니다.",
            "color": 3066993,
            "fields": [{"name": "최신 커밋", "value": "${commitMessage}", "inline": false}]
          }]
        }
        """
        sh "curl -X POST -H 'Content-Type: application/json' -d '${payload}' '${env.DISCORD_WEBHOOK_URL}'"
      }
    }
    unstable {
      script {
        def commitMessage = sh(returnStdout: true, script: 'git log -1 --pretty=%B').trim().replaceAll('"', '\\\\"').replaceAll("'", "\\\\'")
        def payload = """
        {
          "username": "Jenkins 알리미",
          "avatar_url": "https://www.jenkins.io/images/logos/jenkins/jenkins.png",
          "embeds": [{
            "title": "테스트 실패 (불안정) :warning:",
            "description": "**[${env.JOB_NAME} #${env.BUILD_NUMBER}](${env.BUILD_URL})** 테스트 중 일부가 실패했습니다.",
            "color": 16753920,
            "fields": [{"name": "최신 커밋", "value": "${commitMessage}", "inline": false}]
          }]
        }
        """
        sh "curl -X POST -H 'Content-Type: application/json' -d '${payload}' '${env.DISCORD_WEBHOOK_URL}'"
      }
    }
    failure {
      script {
        def commitMessage = sh(returnStdout: true, script: 'git log -1 --pretty=%B').trim().replaceAll('"', '\\\\"').replaceAll("'", "\\\\'")
        def payload = """
        {
          "username": "Jenkins 알리미",
          "avatar_url": "https://www.jenkins.io/images/logos/jenkins/jenkins.png",
          "embeds": [{
            "title": "빌드 실패 :x:",
            "description": "**[${env.JOB_NAME} #${env.BUILD_NUMBER}](${env.BUILD_URL})** 빌드 중 문제가 발생했습니다.",
            "color": 15158332,
            "fields": [{"name": "최신 커밋", "value": "${commitMessage}", "inline": false}]
          }]
        }
        """
        sh "curl -X POST -H 'Content-Type: application/json' -d '${payload}' '${env.DISCORD_WEBHOOK_URL}'"
      }
    }
  }
}