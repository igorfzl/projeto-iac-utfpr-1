output "ip_address" {
  value = {
    for k, v in libvirt_domain.domain-ubuntu : k => try(v.network_interface[0].addresses[0], "pending")
  }
}

resource "local_file" "ansible_inventory" {
  filename = "${path.module}/../ansible/inventory.ini"
  content  = <<-EOF
    [appservers]
    app01 ansible_host=${try(libvirt_domain.domain-ubuntu["app01"].network_interface[0].addresses[0], "")}

    [proxyservers]
    nginx01 ansible_host=${try(libvirt_domain.domain-ubuntu["nginx01"].network_interface[0].addresses[0], "")}

    [dbservers]
    db01 ansible_host=${try(libvirt_domain.domain-ubuntu["db01"].network_interface[0].addresses[0], "")}

    [all:vars]
    ansible_user=ansible
    ansible_ssh_private_key_file=~/.ssh/id_ed25519
    ansible_ssh_common_args='-o StrictHostKeyChecking=no'
    ansible_python_interpreter=/usr/bin/python3
    db_host=${try(libvirt_domain.domain-ubuntu["db01"].network_interface[0].addresses[0], "")}
    app_host=${try(libvirt_domain.domain-ubuntu["app01"].network_interface[0].addresses[0], "")}
  EOF
}
