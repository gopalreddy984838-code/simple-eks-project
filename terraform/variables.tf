variable "aws_region" {
  type = string
  default = "ap-south-1"
}
variable "cluster_name" {
  type = string
  default = "react-fastapi-learning"
}
variable "github_owner" {
  type = string
}
variable "github_repository" {
  type = string
}
variable "aws_account_id" {
  type = string
}
variable "node_instance_type" {
  type = string
  default = "m7i-flex.large"
}
