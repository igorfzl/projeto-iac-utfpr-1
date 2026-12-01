variable "ssh_public_key_file" {
  type = string
}

variable "ssh_private_key_file" {
  type = string
}

variable "image_source_path" {
  type = string
}

variable "net_domain" {
  type    = string
  default = "local"
}

variable "net_address" {
  type    = string
  default = "10.10.20.0/24"
}

variable "vms" {
  type = map(object({
    vcpu   = number
    memory = number
  }))
}