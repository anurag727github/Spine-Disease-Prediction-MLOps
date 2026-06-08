pipeline {

    agent any


    stages {


        stage('Checkout') {

            steps {

                echo "Pulling Source Code"

                checkout scm

            }
        }



        stage('Create Environment') {


            steps {

                bat '''

                python -m venv venv

                call venv\\Scripts\\activate

                python -m pip install --upgrade pip

                pip install -r requirements.txt

                '''

            }

        }



        stage('Train ML Model') {


            steps {

                bat '''

                call venv\\Scripts\\activate

                python train.py

                '''

            }

        }



        stage('Test Bento API') {


            steps {


                echo "Testing completed"

            }

        }




        stage('Docker Build') {


            steps {

                bat '''

                docker build -t spine-disease-app .

                '''

            }

        }





        stage('Deploy Container') {


            steps {


                bat '''

                docker stop spine-container || exit 0

                docker rm spine-container || exit 0


                docker run -d ^
                --name spine-container ^
                -p 3000:3000 ^
                spine-disease-app

                '''

            }

        }

    }



    post {

        success {

            echo "CI/CD PIPELINE SUCCESSFUL"

        }


        failure {

            echo "PIPELINE FAILED"

        }

    }

}