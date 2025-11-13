pipeline {
  agent { label 'powerful-agent' }

  environment {
    DISCORD_WEBHOOK_URL = credentials('discord_webhook_url_seungki-cho')
    QATRACK_CREDENTIALS = credentials('elice_seungki-cho')
  }

  options { timestamps() }

  stages {
    stage('Checkout') {
      steps {
        checkout scm
      }
    }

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

    stage('Install') {
      steps {
        sh '''
          set -e

          export DEBIAN_FRONTEND=noninteractive

          sudo apt-get update
          sudo apt-get install -y --no-install-recommends \
              python3 \
              python3-venv \
              chromium \
              chromium-driver \
              wget \
              unzip \
              fontconfig

          python3 -m venv .venv
          . .venv/bin/activate

          pip install --upgrade pip
          pip install -r requirements.txt

          mkdir -p reports
        '''
      }
    }

    stage('Test') {
      steps {
        sh '''
          set -e
          . .venv/bin/activate

          export QATRACK_USERNAME=$QATRACK_CREDENTIALS_USR
          export QATRACK_PASSWORD=$QATRACK_CREDENTIALS_PSW

          pytest -n auto --ignore=tests/test_language.py --html=reports/pytest-report.html --self-contained-html
        '''
      }

      post {
        always {
          publishHTML(target: [
            reportDir: 'reports',
            reportFiles: 'pytest-report.html',
            reportName: 'Pytest HTML Report',
            allowMissing: false,
            alwaysLinkToLastBuild: true,
            keepAll: true
          ])
        }
      }
    }

    stage('Report') {
      steps {
        echo 'No tests executed — skipping JUnit publishing.'
        archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**', fingerprint: true, allowEmptyArchive: true
      }
    }
  }

  post {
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