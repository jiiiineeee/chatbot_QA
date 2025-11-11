// Empty Jenkinsfile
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
                script {
                    if (isUnix()) {
                        // macOS / Linux
                        sh '''
                            set -e
                            PY=/opt/homebrew/bin/python3.14
                            "$PY" -m venv .venv
                            . .venv/bin/activate
                            python -m pip install --upgrade pip
                            pip install -r requirements.txt pytest-html
                            mkdir -p reports
                        '''
                    } else {
                        // Windows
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
            }
        }

        stage('Test') {
            steps {
                script {
                    if (isUnix()) {
                        sh '''
                            . .venv/bin/activate
                            pytest --html=reports/report.html --self-contained-html || true
                        '''
                    } else {
                        bat '''
                            @echo on
                            call .venv\\Scripts\\activate
                            pytest --html=reports\\report.html --self-contained-html || exit /b 0
                        '''
                    }
                }
            }
        }

        stage('Report') {
            steps {
                echo 'Publishing artifacts...'
                archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**', fingerprint: true, allowEmptyArchive: true
            }
        }
    }
}
