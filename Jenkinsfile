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

    environment {
        QATRACK_USERNAME = credentials('QATRACK_USERNAME')
        QATRACK_PASSWORD = credentials('QATRACK_PASSWORD')
    }

    stages {

        stage('Checkout') {
            steps {
                bat """
                    if exist repo rmdir /s /q repo
                    git clone https://kdt-gitlab.elice.io/qa_track/class_02/qa-project1/team_5/5-helpy-chat.git repo
                """
            }
        }

        stage('Test') {
            steps {
                bat """
                    cd repo
        
                    python --version
                    pip --version
        
                    pip install --upgrade pip
                    pip install -r requirements.txt
                    pip install pytest-html
                    pip install webdriver-manager
                    
                    if not exist reports mkdir reports

                    pytest ^
                        --html=reports/report.html ^
                        --self-contained-html ^
                        --disable-warnings ^
                        --durations=10 ^
                        -vv ^
                        -r fE
                """
            }
        }

        stage('Report') {
            steps {
                archiveArtifacts artifacts: 'repo/reports/**', fingerprint: true
            }
        }
    }
}
