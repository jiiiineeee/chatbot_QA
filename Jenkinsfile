pipeline {
  agent { label 'powerful-agent' }
  options { timestamps() }

  stages {
    stage('Checkout') {
      steps { checkout scm }
    }

    stage('Prepare .env') {
      steps {
        withCredentials([
          string(credentialsId: 'QATRACK_USERNAME', variable: 'QUSER'),
          string(credentialsId: 'QATRACK_PASSWORD', variable: 'QPASS')
        ]) {
          script {
            writeFile file: '.env',
            text: "QATRACK_USERNAME=${QUSER}\nQATRACK_PASSWORD=${QPASS}\n"
          }
        }
      }
    }

    stage('Install') {
      steps {
        sh '''
          set -e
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
        sh '''
          set -e
          . .venv/bin/activate
          export $(grep -v '^#' .env | xargs -r)
          rm -rf allure-results
          mkdir -p reports allure-results
          pytest -vv --disable-warnings -r fE tests/test_newchat.py \
            --html=reports/pytest-report.html \
            --self-contained-html \
            --durations=0 \
            --alluredir=allure-results \
        '''
      }
    }
  }
  
      stage('Lighthouse') {
        steps {
          sh '''
            cd repo
        
            if not exist lighthouse-report mkdir lighthouse-report
        
            echo ========================================
            echo [LHCI] Running Lighthouse CI
            echo ========================================
        
            npx lhci autorun ^
            --collect.url=https://qaproject.elice.io ^
            --collect.numberOfRuns=1 ^
            --upload.target=filesystem ^
            --upload.outputDir=./lighthouse-report ^
            || echo [LHCI] Lighthouse failed
          '''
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