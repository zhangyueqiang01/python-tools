[各目录简介]
ssembly：存放汇编代码的目录
bash：存放bash脚本的目录
bin：存放二进制程序的目录
c：存放c语言教程的目录
cmd: 存放指令帮助文档的目录
databases：存放数据相关内容的目录
git：存放git指令的目录
gnu：存放gnu资料的目录
hardware:存放硬件知识的目录（例如cpu、寄存器等）
kernel：存放内核相关知识的目录
memory：存放内存相关知识的目录
network：存放网络相关内容的目录
other：存放古诗的目录
program:
python2.7:存放python2.7版本代码的目录
software：存放第三方应用程序指令使用帮助的目录
sysutils：存放系统指令帮助的目录
troubleshooting： 存放故障处理案例的目录
src: 存放各类实用源码的的目录


[入口程序和辅助程序介绍]
addnew.sh: 为show选项添加新功能，使用方法./addnew.sh new,然后修改tmp.txt，将需要添加的内容写入指定位置,并将tmp.txt中的内容写入对应的文件即可。

通过运行./mytool.py 添加以下选项可以实现不同的功能，建议克隆到本地后创建软连接 ln -s /workdir/python-tools/mytool.py /usr/bin/mytool


[各类查询参数介绍]
通过运行./mytool.py —show [arg] 可以进行信息展示，以下是对各种不常用的参数的备注

reboot: 系统重启原因定位
shell: shell 概念讲解
launch_ipv6: Linux 上开启ipv6的方法
src2bin: Linux上源代码变成二进制文件的详细过程
syscall_instance: 创建系统调用instance
syscall: 系统调用概念
login: bj2 pool快速登录方法
ubuntu: ubuntu 系统上相关指令的使用
ckernel: 内核编译
nginx: nginx 配置实例
chntpw:  linux上重置windows密码的方法
kdump: kdump相关知识和配置方法
core_dump:  程序崩溃自动产生core文件的方法
cpu_cache: cpu 缓存讲解
boot_fail: 启动失败troubleshooting
cpu_register: cpu寄存器讲解
kerneldir: 内核目录讲解
nic: 网卡配置实例
time: 时钟相关的知识
mod: 查看内核模块依赖关系的方法
newline: 换行符相关的知识
nfs: 配置网络文件系统的方法
regularExp: 常用的正则表达式
xxd: 修改磁盘上特定存储空间的数据，例如破坏mbr，文件系统
losetup: 创建环回设备，例如在本地虚拟一个磁盘文件
process: 进程相关的知识
Hexdump: 调试和分析二进制文件
kthread: 常见内核线程功能概述
lspci/dmidecode: 硬件信息查看
sysctl: 系统级行为调优
keepalived: 实现 VIP 在两台主机上漂移
keepalived_nginx：实现 nginx 的高可用(仅供参考，推荐使用haproxy)
stp: 生成树基本概念介绍
mlag: 多机箱链路聚合基本概念介绍
ftp: ftp交互模式下常用的指令
mysql: mysql 基础指令
elf: 可执行与可链接格式讲解
elf_header: elf 文件头讲解
elf_program_header: elf 文件 Program Header Table 讲解
elf_section_header: elf 文件 Section Header Table 讲解
readelf: 查看 ELF 文件内部结构的命令行工具使用方法
objdump: objdump 指令的使用方法
task_struct：进程结构体简介
lsof: lsof 指令使用帮助
ltrace: 库函数调用跟踪工具使用帮助
smartctl: smartctl 指令使用帮助
lsscsi: lsscsi 指令使用帮助
sub_net: Linux 上网卡次要地址和子接口地址的区别和配置方法
arp: arp 指令使用帮助
selinux: selinux 基础知识和相关指令介绍
cpu_mode: cpu real mode 和 protected mode 讲解
cpu_privilege: cpu 特权级讲解
cpu_component: cpu 各组件介绍
htop: top 命令的增强版,交互式进程查看工具
top: top命令输出内容详解
mem_wr: 磁盘上的信息读取到内存，以及从内存中读取的大致过程
maps: /proc/[pid]/maps 文件介绍
maps: /proc/[pid]/smaps 文件介绍
proc: /proc 目录下各文件介绍
ethtool: 网卡灯闪烁、网卡速度、双工半双工、驱动、缓存等信息
iperf3: 带宽测试方法
storage_unit: KB MB GB TB PB EB 介绍
eg: 创建新内容的模板
fio: 磁盘性能测试工具使用方法
uname: 内核版本号(kernel version)解读
crun: 用 hello world C 语言程序说明编译和连接的详细过程
shadow: /etc/shadow 文件详解
port: 端口扫描和指定端口登录instance
ipv6: ipv6 相关内容讲解
lan: 各类编程语言(机器、汇编、脚本、编译型)、编译器简介
kpath: linux内核源码中的常见结构体(struct)、函数(function)、变量所在路径
chpath: 在Linux环境下c语言中常见的头文件路径和头文件包含的常见函数简介
psstat: 进程状态解读,以及常见的示例
cpu_flags: cpu 的各个flag所代表的意思讲解
asm_cmd: 汇编指令大全
date: 时间戳相关示例
s2e: c和汇编从源码到可执行文件的大致过程简介
ansible: ansible 常用指令
docker_image: docker 镜像解读
docker_file: docker file 解读
docker_docker0: docker0详解
docker_run: docker 运行容器时可添加的各类选项大全
dockerdir: /var/lib/docker 目录解读
ping: ping命令使用帮助
net: Linux 内核收发网络包流程
rootdir: Linux系统'/'目录下的目录功能简介(根目录下文件)
linux_route: 将Linux机器配置成路由器的方法
sec_enh: Linux主机安全加固常见内容
net_name: Linux 网卡命名中带有@符号类型的网卡名称解读
rsyslog_conf: rsyslog.conf 配置文件讲解
rsyslogd: rsyslogd 服务介绍
rsyslog_server: 将日志发送到指定服务器中
rsyslog_mysql: 将日志发送到数据库中
rsyslog_web: 通过 LogAnalyzer 快速展示 rsyslog 入库日志
mysql_secure_installation: mysql 数据库初始化配置
journalctl: journalctl and systemd-journald.service 简介
logger: logger 指令简介
logrotate: 日志轮询备份简介
auditd: 日志审计简介
pam: 相关信息速查
hosts_allow: /etc/hosts.allow 文件简介
hosts_deny: /etc/hosts.deny 文件简介,通上(aa --show hosts_allow)
gs: 天翼云 4.0 gostack gs常用指令
chkconfig: 开机自启动指令chkconfig讲解
chkrootkit: Linux杀毒软件讲解
host_conf: /etc/host.conf文件讲解 multi off / nospoof on (ip 绑定，ip 伪装功能)
jobs: 前台后台进程切换，终端退出，进程不退出的方法(fg,bg,nohub,disown,tmux)
login_defs: /etc/login.defs文件讲解
k8s: k8s 相关的指令kubectl,crictl
kubectl: k8s 指令输出讲解
haproxy: HA 10秒快速入门
ovs: ovs 相关的一些指令
threads: 线程概述
ceph: ceph 相关的指令速查
NetworkManager: 网络管理服务NetworkManager和network服务的区别
eth0: 网卡eth0下的每一个参数进行详细的讲解
nslookup: nslookup 指令使用帮助(DNS)
dnf: dnf 命令简介
rpm: rpm 命令使用帮助
yum: yum cmd usage
curl: curl cmd usage
gotty: 将Linux的命令行通过web展示的方法，需要 AI/工程师 远程支撑,又不方便提供ssh账号密码的情况下使用
alias: 别名快捷设置
ps: ps 命令使用示例
fs: Linux 下的文件系统大全
ns: namespace 简介
docker_repo: 国内可用的公网docker repo
docker_theory: docker 理论知识概述
cgroup: cgroup 简介
cgroup_ns: cgroup name space 简介
docker_img_create: 快速构建docker镜像的方法
rootfs: 快速制作 mini linux的方法
groupinstall: 常见的各类rpm group示例
ldd: ldd 简介
xargs: 将输出的内容转换为命令行参数(批处理)
chroot: chroot 使用示例
procfs: proc 文件系统简介
sysfs: sys 文件系统简介
tmpfs: tmpfs 简介
cgroupfs: cgroupfs 文件系统概述，cgroup使用示例
systemd_cgroup: systemd unit files 文件于cgroup的关系
qemu_img: qemu-img指令简介
qcow2: qcow2简介
ssh: ssh cmd usage instance
numa: numa related info
gpucmd: check gpu related info 
gem: 自研HA相关的指令
ipmitool: 服务器远程BMC工具使用方法
nethogs: linux 查看进程带宽使用情况
liutong: H3C 交换机做流统
raid: raid 简介

aa --show c --item current : 通过 current 宏查看进程属性的示例代码
aa --show c --item cpu_consume: cpu 负载打满源代码

############################################################# Business Plan ########################################################################

1、实现 mini docker 付费课程
用：
unshare
chroot
veth
bridge
cgroup

手写一个容器。

这个过程会让你真正理解 Docker。


2、 mini openstack 付费课程

3、 mini linux os 付费课程

4、安全加固pam 付费课程

############################################################### next to do #########################################################################

# 这里显示的都是没来及做的，做完后，移动到上面
dockerfs: docker image file system introduce (OverlayFS)
overlay-network:
podman: podman 简介
systemctl: systemctl 命令介绍
rpm_build: 制作 rpm 包
createrepo: 制作yum仓库
aiagent: 在linux上安装一个ai助手，帮助完成所有的操作
virsh: 指令需要补全
kvm:
ntp:
chrony:
rc.d:
xinetd:
tuned:
snmp:
Grafana:
rabbitmq:
tmux:
在k8s上运行nginx(网络、镜像):
crictl:
sort: 排序指令使用帮助
uniq: 去重指令使用帮助
etcd:
dhclient:
LVS:
cfs: 进程调度算法概述（process scheduler）
nslookup:
ovs-tcpdump:
dpdk:
efi:
lscpu:
hypervisor:
nvidia-smi:
network_service: 
dig:
guestmount:
gpt: gpt 分区概述
net_namespace: 网络命名空间概述
bash 命令行中，多进程是怎么运行的，分前后还是并发的
yum-config-manager:
kubeadm: k8s 集群建造师
kubelet: k8s 节点代理人
kubectl: k8s 集群管理员(upgrade)
ctr: k8s 镜像管理，导入
watch:
snapshot:
go 语言入门
docker 容器运行起来的详细过程是啥
pstree: 进程/线程树查看
魔方高阶玩儿法：
resume:构建了个人知识库开源项目，融汇了个人毕生所学运维知识(包含了数十款运维小工具)
man: 帮助手册 man man
astyyle:代码自动格式化
/proc/<pid>/ns进程的命名空间详解
sys: /sys 目录下各文件介绍
pidof:
用python3新建一个专门运行自己开发的程序的工具助手：
ps: upgrade(ps 所有的选项)
process_ns: 进程命名空间概述namespace
lsns: 查看命名空间namespace
readlink:
unshare: 创建命名空间namespace
mount: 挂载命令使用案例(upgrade)
symbol: bash 下各类常见的符号示例($$ $1 $#)
vfs: 虚拟文件系统简介
mkdir: mkdir -p /tmp/mycontainer/rootfs/{proc,sys,dev,root,tmp}
EOF:
unit_files: systemd下的unit文件配置示例
systemctl: systemctl 指令使用示例
tree: tree -L 2 /sys/fs/cgroup
systemd: update 进程启动流程
docker 如何把静态的镜像文件组合成为一个完成的根文件系统的
nmap:
readjson: 友好的转换json格式的数据，人类可读,程序位于/src目录下，使用方法查看/src/readme文件
runc: 容器运行时讲解
tar: tar -C rootfs -czf layer.tar .
gcc:
devtmpfs:
securityfs:
ramfs:
tee: echo performance | tee /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor
disksnapshot:
创建一个Linux上无法删除的进程
ln: ln cmd usage instance
osp_sch:open stack vm 创建时候的调度算法
协商离职，居家办公落实
sort
手写docker
制作 k8s 课件
实现被动收入
通过pop访问互联网,全0路由配置
搭建红警对战平台
