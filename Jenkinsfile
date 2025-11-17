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
