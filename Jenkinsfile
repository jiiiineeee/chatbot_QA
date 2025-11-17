// pipeline {
//   agent any

//   environment {
//     DISCORD_WEBHOOK_URL = credentials('discord_webhook_url_seungki-cho')
//   }

//   options { timestamps() }

//   stages {
//     stage('Checkout') {
//       steps {
//         checkout scm
//       }
//     }

//     stage('Notify Build Start') {
//       steps {
//         script {
//           def commitMessage = sh(returnStdout: true, script: 'git log -1 --pretty=%B').trim().replaceAll('"', '\\\\"').replaceAll("'", "\\\\'")
//           def payload = """
//           {
//             "username": "Jenkins 알리미",
//             "avatar_url": "https://www.jenkins.io/images/logos/jenkins/jenkins.png",
//             "embeds": [{
//               "title": "빌드 시작 :rocket:",
//               "description": "**[${env.JOB_NAME} #${env.BUILD_NUMBER}](${env.BUILD_URL})** 빌드를 시작합니다.",
//               "color": 8421504,
//               "fields": [{"name": "최신 커밋", "value": "${commitMessage}", "inline": false}]
//             }]
//           }
//           """
//           sh "curl -X POST -H 'Content-Type: application/json' -d '${payload}' '${env.DISCORD_WEBHOOK_URL}'"
//         }
//       }
//     }

//     stage('Install') {
//       steps {
//         sh '''
//           set -e
//           python3 -m venv .venv
//           . .venv/bin/activate

//           pip install --upgrade pip
//           pip install -r requirements.txt pytest-html

//           mkdir -p reports
//         '''
//       }
//     }

//     stage('Report') {
//       steps {
//         echo 'No tests executed — skipping JUnit publishing.'
//         archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**', fingerprint: true, allowEmptyArchive: true
//       }
//     }
//   }

//   post {
//     success {
//       script {
//         def commitMessage = sh(returnStdout: true, script: 'git log -1 --pretty=%B').trim().replaceAll('"', '\\\\"').replaceAll("'", "\\\\'")
//         def payload = """
//         {
//           "username": "Jenkins 알리미",
//           "avatar_url": "https://www.jenkins.io/images/logos/jenkins/jenkins.png",
//           "embeds": [{
//             "title": "빌드 성공 :white_check_mark:",
//             "description": "**[${env.JOB_NAME} #${env.BUILD_NUMBER}](${env.BUILD_URL})** 빌드가 성공적으로 완료되었습니다.",
//             "color": 3066993,
//             "fields": [{"name": "최신 커밋", "value": "${commitMessage}", "inline": false}]
//           }]
//         }
//         """
//         sh "curl -X POST -H 'Content-Type: application/json' -d '${payload}' '${env.DISCORD_WEBHOOK_URL}'"
//       }
//     }
//     failure {
//       script {
//         def commitMessage = sh(returnStdout: true, script: 'git log -1 --pretty=%B').trim().replaceAll('"', '\\\\"').replaceAll("'", "\\\\'")
//         def payload = """
//         {
//           "username": "Jenkins 알리미",
//           "avatar_url": "https://www.jenkins.io/images/logos/jenkins/jenkins.png",
//           "embeds": [{
//             "title": "빌드 실패 :x:",
//             "description": "**[${env.JOB_NAME} #${env.BUILD_NUMBER}](${env.BUILD_URL})** 빌드 중 문제가 발생했습니다.",
//             "color": 15158332,
//             "fields": [{"name": "최신 커밋", "value": "${commitMessage}", "inline": false}]
//           }]
//         }
//         """
//         sh "curl -X POST -H 'Content-Type: application/json' -d '${payload}' '${env.DISCORD_WEBHOOK_URL}'"
//       }
//     }
//   }
// }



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
