ssh_public_key_file  = "~/.ssh/id_ed25519.pub"
ssh_private_key_file = "~/.ssh/id_ed25519"
image_source_path    = "/home/igor/Documentos/projeto-iac-utfpr/terraform/noble-server-cloudimg-amd64.img"

vms = {
  "app01"   = { vcpu = 1, memory = 1024 }
  "nginx01" = { vcpu = 1, memory = 512 }
  "db01"    = { vcpu = 1, memory = 1024 }
}