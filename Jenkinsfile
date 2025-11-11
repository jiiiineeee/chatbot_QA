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
                    rem ✅ Python 설치 경로 확인 후 수정하세요!
                    set PY= C:\\Python314\\python.exe

                    rem ✅ Python 버전 출력
                    %PY% --version

                    rem ✅ 가상환경 생성 및 활성화
                    %PY% -m venv .venv
                    call .venv\\Scripts\\activate

                    rem ✅ pip 최신화 및 한국 PyPI 미러 사용 (속도 향상)
                    python -m pip install --upgrade pip -i https://mirror.kakao.com/pypi/simple

                    rem ✅ 프로젝트 의존성 설치
                    pip install -r requirements.txt pytest-html -i https://mirror.kakao.com/pypi/simple

                    rem ✅ 리포트 폴더 생성 (없으면)
                    if not exist reports mkdir reports
                '''
            }
        }

        // stage('Test') {
        //     steps {
        //         bat '''
        //             @echo on
        //             call .venv\\Scripts\\activate

        //             rem ✅ pytest 실행 및 HTML 리포트 생성
        //             pytest --html=reports\\report.html --self-contained-html || exit /b 0
        //         '''
        //     }
        // }

        stage('Report') {
            steps {
                echo 'Publishing artifacts...'
                archiveArtifacts artifacts: 'reports/**, screenshots/**, logs/**', fingerprint: true, allowEmptyArchive: true
            }
        }
    }
}
