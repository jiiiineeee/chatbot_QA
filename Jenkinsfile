pipeline {
  agent any
  options { timestamps() }

  stages {
    stage('Checkout') {
      steps {
        checkout scm
      }
    }

    stage('Install') {
      steps {
        sh '''
          set -e
          python3 -m venv .venv
          . .venv/bin/activate

          pip install --upgrade pip
          pip install -r requirements.txt pytest pytest-html

          mkdir -p reports
        '''
      }
    }

    stage('Test') {
      steps {
        sh '''
          # 테스트 실패하더라도 레포트 수집 위해 종료 코드 무시
          set +e
          . .venv/bin/activate
          pytest -q \
            --junitxml=reports/junit.xml \
            --html=reports/report.html --self-contained-html
          EXIT_CODE=$?
          set -e
          exit $EXIT_CODE
        '''
      }
    }

    stage('Report') {
      steps {
        script {
          if (fileExists('reports/junit.xml')) {
            junit testResults: 'reports/**/*.xml', allowEmptyResults: true
          } else {
            echo 'No tests executed — skipping JUnit publishing.'
          }
        }
        archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**', fingerprint: true, allowEmptyArchive: true
      }
    }
  }
}
