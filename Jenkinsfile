pipeline {
  agent any

  environment {
    IMAGE = 'mrnightfoxnagi/devops-notes'
    TAG = "build-${BUILD_NUMBER}"
    DOCKERHUB = credentials('dockerhub-creds')
  }

  stages {
    stage('Test') {
      steps {
        sh '''
          python3 -m venv .venv
          . .venv/bin/activate
          pip install -r requirements.txt pytest
          pytest -q
        '''
      }
    }

    stage('Build image') {
      steps {
        sh 'docker build -t $IMAGE:$TAG .'
      }
    }

    stage('Push image') {
      steps {
        sh 'echo "$DOCKERHUB_PSW" | docker login -u "$DOCKERHUB_USR" --password-stdin'
        sh 'docker push $IMAGE:$TAG'
      }
    }

    stage('Deploy') {
      steps {
        sh 'kubectl set image deployment/notes-api notes-api=$IMAGE:$TAG'
        sh 'kubectl rollout status deployment/notes-api --timeout=120s'
      }
    }
  }
}
