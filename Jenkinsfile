pipeline {
    agent { label 'windows' }

    options {
        timestamps()
    }

    parameters {
        choice(
            name: 'TEST_SUITE',
            choices: ['smoke', 'regression'],
            description: 'Select Pytest suite'
        )
    }

    stages {

        stage('Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python Environment') {
            steps {
                bat '''
                    python -m venv venv
                    call venv\\Scripts\\activate.bat
                    python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Execute Pytest Tests') {
            steps {
                bat '''
                    if not exist reports mkdir reports

                    venv\\Scripts\\python.exe -m pytest tests ^
                    -m %TEST_SUITE% ^
                    -n 3 ^
                    -v ^
                    --headless ^
                    --html=reports\\automation_report.html ^
                    --self-contained-html ^
                    --junitxml=reports\\junit.xml
                '''
            }
        }
    }

    post {
        always {

            junit(
                testResults: 'reports/junit.xml',
                allowEmptyResults: true
            )

            publishHTML(target: [
                reportDir: 'reports',
                reportFiles: 'automation_report.html',
                reportName: 'Pytest Automation Report',
                keepAll: true,
                alwaysLinkToLastBuild: true,
                allowMissing: true
            ])

            archiveArtifacts(
                artifacts: 'reports/**/*',
                allowEmptyArchive: true
            )
        }
    }
}