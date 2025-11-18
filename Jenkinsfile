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

        stage('Check & Install Node') {
            steps {
                bat """
                    echo Checking Node.js...
                    node --version || (
                        echo Node.js not found. Installing...
                        powershell -Command "winget install --id OpenJS.NodeJS.LTS -e --source winget"
                        setx PATH "%PATH%;C:\\Program Files\\nodejs"
                    )

                    echo Checking npm...
                    npm --version || (
                        echo npm not found.
                    )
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

                    pytest tests ^
                        --html=reports/report.html ^
                        --self-contained-html ^
                        --disable-warnings ^
                        --durations=10 ^
                        -vv ^
                        -r fE
                """
            }
        }

      stage('Lighthouse') {
            steps {
                bat """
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
                """
            }
        }





        stage('Report') {
            steps {
                archiveArtifacts artifacts: 'repo/reports/**', fingerprint: true
                archiveArtifacts artifacts: 'repo/lighthouse-report/**', fingerprint: true
            }
        }
    }
}
