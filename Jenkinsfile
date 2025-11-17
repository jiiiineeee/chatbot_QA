pipeline {
    agent any

    environment {
        TEST_CREDENTIALS = credentials('test_login')  // Jenkins에 저장한 로그인 정보
        QATRACK_USERNAME = "${TEST_CREDENTIALS_USR}"
        QATRACK_PASSWORD = "${TEST_CREDENTIALS_PSW}"
    }

    options { timestamps() }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install') {
            steps {
                powershell '''
                    $ErrorActionPreference = "Stop"

                    Write-Host "=== Creating virtual environment ==="
                    python -m venv .venv

                    Write-Host "=== Activating virtual environment and installing ==="
                    & .\\.venv\\Scripts\\Activate.ps1
                    pip install --upgrade pip
                    pip install -r requirements.txt pytest-html

                    Write-Host "=== Creating reports folder ==="
                    if (!(Test-Path reports)) { New-Item -ItemType Directory -Path reports | Out-Null }

                    Write-Host "=== Installation complete ==="
                '''
            }
        }

        stage('Test') {
            steps {
                // 테스트 실패해도 파이프라인은 계속 진행
                catchError(buildResult: 'SUCCESS', stageResult: 'FAILURE') {
                    powershell '''
                        $ErrorActionPreference = "Stop"
                        & .\\.venv\\Scripts\\Activate.ps1

                        Write-Host "=== Running specific test file: tests/test_account.py ==="

                        pytest tests\\test_account.py `
                               --html=reports\\report.html `
                               --self-contained-html `
                               --durations=10
                    '''
                }
            }
        }

        stage('Report') {
            steps {
                echo 'Archiving test reports...'
                archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**',
                                  fingerprint: true,
                                  allowEmptyArchive: true
            }
        }
    }

    post {
        always {
            echo 'Build finished'
        }
        success {
            echo 'Tests passed ✅'
        }
        failure {
            echo 'Tests failed ❌'
        }
    }
}
