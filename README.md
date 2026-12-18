# React + FastAPI + PostgreSQL on EKS

Beginner learning project using React (JavaScript), FastAPI, PostgreSQL, Docker, ECR, EKS, Terraform and GitHub Actions.

## Architecture
Browser → internet-facing Network Load Balancer → React/Nginx → FastAPI → PostgreSQL StatefulSet + EBS PVC.

Terraform provisions a two-AZ public-subnet VPC (no NAT Gateway), EKS with one managed worker, ECR, EBS CSI permissions, AWS Load Balancer Controller IAM/Helm installation, and GitHub Actions OIDC deployment role.

## Cost warning
Correct instance spelling: `m7i-flex.large`. Do not assume it is Free Tier eligible. EKS control plane, EC2, EBS, public IPv4 and NLB can all incur charges. This is a low-complexity learning cluster, not a free deployment. Verify regional instance availability and current AWS pricing before applying. One worker node is a single point of failure.

## Requirements
AWS CLI configured, Terraform >= 1.6, kubectl, Docker, GitHub repository. Region defaults to `ap-south-1`.

## Deploy
1. In AWS IAM, create the GitHub OIDC provider once if absent:
   `aws iam create-open-id-connect-provider --url https://token.actions.githubusercontent.com --client-id-list sts.amazonaws.com --thumbprint-list 6938fd4d98bab03faadb97b34396831e3780aea1`
2. `cd terraform`; copy `terraform.tfvars.example` to `terraform.tfvars`; set AWS account ID, GitHub owner and repository.
3. Run `terraform init`, `terraform plan`, `terraform apply`.
4. In GitHub → Settings → Secrets and variables → Actions → Variables, set `AWS_REGION`, `EKS_CLUSTER_NAME`, `AWS_ROLE_ARN`, `ECR_FRONTEND`, `ECR_BACKEND`, and `LBC_ROLE_ARN` from Terraform outputs.
5. Push to `main`. Workflow builds and pushes both images and applies Kubernetes manifests.
6. Check:
   `aws eks update-kubeconfig --region ap-south-1 --name react-fastapi-learning`
   `kubectl get nodes`
   `kubectl get pods,svc -n learning-app`
7. Open the frontend Service `EXTERNAL-IP` hostname once provisioned.

## Local development
Backend: `cd backend; pip install -r requirements.txt; uvicorn app.main:app --reload --port 8000`
Frontend: `cd frontend; npm install; npm run dev` (for local dev, configure Vite proxy or use the deployed Nginx proxy).

## Cleanup
Delete app resources first: `kubectl delete namespace learning-app`; then `cd terraform; terraform destroy`. Check for leftover EBS volumes, load balancers and public IPv4 resources.

## Learning notes
The cluster API endpoint CIDR is open in this starter configuration for easier learning; restrict it to your public IP `/32` before applying when possible. The PostgreSQL password in the manifests is a demonstration value: change it before deployment. This baseline intentionally omits TLS, backups, secret rotation, HA, monitoring and production network hardening. Do not commit tfvars, Terraform state or real secrets.
