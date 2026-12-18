output "cluster_name" {
  value = module.eks.cluster_name
}
output "github_actions_role_arn" {
  value = aws_iam_role.github.arn
}
output "frontend_repository_url" {
  value = aws_ecr_repository.frontend.repository_url
}
output "backend_repository_url" {
  value = aws_ecr_repository.backend.repository_url
}
output "region" {
  value = var.aws_region
}

output "load_balancer_controller_role_arn" {
  value = aws_iam_role.lbc.arn
}
