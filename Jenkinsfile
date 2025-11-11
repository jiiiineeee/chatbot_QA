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
        bat '''
          @echo on
          set PY=C:\\Python314\\python.exe
          %PY% -m venv .venv
          call .venv\\Scripts\\activate
          python -m pip install --upgrade pip
          pip install -r requirements.txt pytest-html
          if not exist reports mkdir reports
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
