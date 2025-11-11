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
          pip install -r requirements.txt pytest-html

          mkdir -p reports
        '''
      }
    }

    stage('Report') {
      steps {
        echo 'No tests executed — skipping JUnit publishing.'
        archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**', fingerprint: true, allowEmptyArchive: true
      }
    }
  }
}