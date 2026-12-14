
pipeline {

    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
        skipDefaultCheckout(true)
    }

    environment {
        IMAGE_NAME = 'aadarshsorab/ai-resume-analyzer'
        CONTAINER_NAME = 'ai-resume-analyzer'
        APP_PORT = '5001'
    }

    stages {

        stage('GitHub Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build \
                        -t "$IMAGE_NAME:$BUILD_NUMBER" \
                        -t "$IMAGE_NAME:latest" .
                '''
            }
        }

        stage('Run Automated Tests') {
            steps {
                sh '''
                    docker run --rm \
                        --entrypoint python \
                        "$IMAGE_NAME:$BUILD_NUMBER" \
                        -m unittest tests.test_core -v
                '''
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKERHUB_USERNAME',
                        passwordVariable: 'DOCKERHUB_TOKEN'
                    )
                ]) {
                    sh '''
                        set +x

                        export DOCKER_CONFIG="$(mktemp -d)"

                        trap 'docker logout >/dev/null 2>&1 || true; rm -rf "$DOCKER_CONFIG"' EXIT

                        printf '%s' "$DOCKERHUB_TOKEN" |
                        docker login -u "$DOCKERHUB_USERNAME" --password-stdin

                        docker push "$IMAGE_NAME:$BUILD_NUMBER"

                        docker push "$IMAGE_NAME:latest"
                    '''
                }
            }
        }

        stage('Deploy Application') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'resume-db-credentials',
                        usernameVariable: 'DB_USER',
                        passwordVariable: 'DB_PASSWORD'
                    )
                ]) {
                    sh '''
                        set -eu

                        DB_HOST="$(ip route | awk '/default/ {print $3; exit}')"

                        if [ -z "$DB_HOST" ]; then
                            echo "Could not determine Windows host IP"
                            exit 1
                        fi

                        docker rm -f "$CONTAINER_NAME" || true

                        docker run -d \
                            --name "$CONTAINER_NAME" \
                            --restart unless-stopped \
                            -p "$APP_PORT:5000" \
                            -e DB_HOST="$DB_HOST" \
                            -e DB_PORT="3306" \
                            -e DB_USER="$DB_USER" \
                            -e DB_PASSWORD="$DB_PASSWORD" \
                            -e DB_NAME="resume_analyzer" \
                            "$IMAGE_NAME:latest"

                        echo "Checking application and database..."

                        for attempt in $(seq 1 30); do

                            if curl -fsS "http://127.0.0.1:$APP_PORT/dashboard" | grep -q "Analysis Dashboard"; then
                                echo "Application and database are responding!"
                                exit 0
                            fi

                            sleep 2
                        done

                        echo "Application health check failed."
                        docker logs "$CONTAINER_NAME" || true
                        exit 1
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'AI Resume Analyzer CI/CD Pipeline completed successfully!'
        }

        failure {
            echo 'CI/CD Pipeline failed. Check the Jenkins console output.'
        }
    }
}
