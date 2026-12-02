## Secure Web Application ##
Project Description: A Flask application secured by a Nginx reverse proxy which is an intermediary between the application backend servers
                and the external client. Moreover, the project CI/CD Pipeline intergration.

# Implemented GitHub Actions Workflows to build and deploy the project.

terraform init
terraform fmt
terraform validate
terraform plan
terraform apply

docker ps
docker network inspct app-nginx-network
curl -I http://localhost:8080/health

terraform destroy