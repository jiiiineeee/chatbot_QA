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
          PY=/opt/homebrew/bin/python3.14
          "$PY" -m venv .venv
          . .venv/bin/activate
          python -m pip install --upgrade pip
          pip install -r requirements.txt pytest-html
          mkdir -p reports
        '''
      }
    }
    
    stage('Report') {
      steps {
        echo 'No tests executed — skipping JUnit publishing.'
        // 산출물(있으면)만 보관
        archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**', fingerprint: true, allowEmptyArchive: true
      }
    }
}
}
