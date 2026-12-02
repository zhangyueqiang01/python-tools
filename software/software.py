#!/usr/bin/python
# -*- coding: utf-8 -*-

def print_osp_cmd():
    print("OpenStack usage command:")
    osp_cmd = """
[openstack]
openstack catalog list
openstack endpoint list
openstack compute service list
openstack server show 6e18eca1-497b-4071-ab93-0fd905aba22d

# 查考宿主机上虚拟机最少的宿主机
openstack server list --all-projects --long -c Host | grep -v 'Host' | grep -v '^--' | sort | uniq -c | sort -n | head -n1


[nova]
nova show 6e18eca1-497b-4071-ab93-0fd905aba22d
nova instance-action-list 6e18eca1-497b-4071-ab93-0fd905aba22d
nova get-vnc-console 6e18eca1-497b-4071-ab93-0fd905aba22d novnc
nova volume-attach <instance_id> <volume_id> 
nova volume-detach <instance_id> <volume_id>
nova flavor-show c6.large.2
nova flavor-key c6.large.2 set hw:numa_nodes=2
openstack --os-compute-api-version 2.11 compute service set --disable --disable-reason "Manually disabled" --down compute2 nova-compute


[glance]
qemu-img convert -f qcow2 -O raw CentOS7-40G.qcow2 CentOS7-40G.raw

glance --debug image-create --name "Michael_test" 
--container-format bare 
--disk-format raw 
--visibility private 
--protected False 
--property hw_qemu_guest_agent=yes 
--property os_type="linux" 
--property os_distro="Redhat" 
--property os_version="7.4" 
--property hw_vif_multiqueue_enabled=true 
--property ctcm_enabled=true 
--architecture x86_64 
--property image_version="R1" 
--owner ddcf403cc70a40f2831ec29c06bec3c3 
--progress

glance image-update --owner ownerid imageid
glance image-show imageid
glance image-update --property __support_kvm=true imageid
glance image-upload --file CentOS7-40G.raw --progress --backend ceph_ssd imageid


[neutron]
neutron  quota-update  --loadbalancer  --tenant_id  tenantID
neutron  quota-update  --loadbalancer=10  --tenant_id  tenantID


[cinder]

[Authentication]
source set_env < <(echo  ;echo 1; echo FusionSphere123);TMOUT=0

[CTCloud]
1、kvm架构
Internet——ECS_UI——APICom——级联层cascading——nova proxy——被级联层openstack（POD）——nova-compute——VM

nova instance-action-list uuid
根据req_id查看操作详情
nova --service-type compute-ext instance-action uuid req_id
nova-sheduler日志
/var/log/fusionsphere/component/nova-scheduler/*
如果调度到pod信息，但在被级联层未查到虚拟机创建信息，查看nova-proxy日志
查询nova-proxy主节点：
cps template-instance-list --service nova nova-proxy00H
登录nova-proxy主节点，,查看nova-proxy日志nova-proxy日志
/var/log/fusionsphere/component/nova proxy00H/*

获取被级联层虚拟机uuid
nova list --all-t [--deleted] --name uuid (级联层)
//[--deleted]查询环境中已经删除的虚机
获取操作的req_id
nova instance-action-list uuid (被级联层)
根据req_id获取操作详情
nova --service-type compute-ext instance-action uuid (被级联层)  req_id

日志
/var/log/fusionsphere/component/nova-scheduler/*
/var/log/fusionsphere/component/nova-conductor/*
/var/log/fusionsphere/component/nova-compute/*

过滤
zgrep req-b2dc3cca-2177-4a4c-825d-144d4be17fba /var/log/fusionsphere/component/nova-*/*
zgrep：专门用于搜索压缩的文件，通常是gzip压缩的文件（.gz 后缀），zgrep 也可以在未压缩的文件中过滤，并且语法与标准的 grep 命令非常相似
   """
    print(osp_cmd)  

def print_ceph_cmd():
    ceph_cmd = """

############################################################# 集群状态与健康 #####################################################################
# 集群概要状态
ceph -s
ceph status

# 实时监控集群事件（持续刷新）
ceph -w

# 健康详情（排查警告/错误）
ceph health
ceph health detail

# 集群存储用量（总+各Pool）
ceph df
ceph df detail

# 版本信息
ceph --version
ceph versions
########################################################### Monitor (MON) 管理 ##################################################################
# MON 状态与仲裁
ceph mon stat
ceph quorum_status

# 查看 MON 映射
ceph mon dump

# 添加/删除 MON 节点
ceph mon add <mon-name> <ip>:6789
ceph mon remove <mon-name>
########################################################## Manager (MGR) 管理 ###################################################################
# MGR 状态
ceph mgr stat
ceph mgr dump

# 启用/禁用 MGR 模块（如 dashboard、prometheus）
ceph mgr module enable <module>
ceph mgr module disable <module>

# 查看 MGR 模块状态
ceph mgr module ls
########################################################### OSD 管理（核心） #####################################################################
# 查看 OSD 状态
ceph osd stat
ceph osd tree          # CRUSH 树形结构（host/rack/row）
ceph osd df            # OSD 磁盘使用率
ceph osd dump

# OSD 上下线/踢出
ceph osd up <osd-id>
ceph osd down <osd-id>
ceph osd in <osd-id>
ceph osd out <osd-id>  # 踢出集群（数据迁移）

# 标记 OSD 已销毁/删除
ceph osd destroy <osd-id> --yes-i-really-mean-it
ceph osd rm <osd-id>

# 重设 OSD 权重
ceph osd crush reweight osd.<osd-id> <weight>

# 批量操作
ceph osd safe-to-destroy <osd-id>  # 检查是否可安全删除
ceph osd find <osd-id>            # 定位 OSD 所在主机
############################################################## Pool 管理 ########################################################################
# 列出 Pool
ceph osd lspools
ceph osd pool ls

# 创建 Pool（指定 PG 数）
ceph osd pool create <pool-name> <pg-num> <pgp-num>

# 删除 Pool（危险！）
ceph osd pool delete <pool-name> <pool-name> --yes-i-really-mean-it

# 重命名 Pool
ceph osd pool rename <old> <new>

# 设置 Pool 副本数
ceph osd pool set <pool-name> size <num>
ceph osd pool set <pool-name> min_size <num>

# 启用应用类型（rbd/cephfs/rgw）
ceph osd pool application enable <pool-name> rbd
ceph osd pool application enable <pool-name> cephfs
ceph osd pool application enable <pool-name> rgw

# 配额/缓存/CRUSH 规则
ceph osd pool set-quota <pool-name> max_objects <count>
ceph osd pool set-quota <pool-name> max_bytes <bytes>
ceph osd pool set <pool-name> crush_rule <rule-name>
######################################################## Placement Group (PG) 管理 ##############################################################
# PG 状态统计
ceph pg stat
ceph pg dump
ceph pg dump --format json-pretty

# 查看异常 PG
ceph pg stat | grep -E 'active+clean|down|undersized|degraded'

# 修复/均衡 PG
ceph pg repair <pg-id>
ceph pg deep-scrub <pg-id>
ceph osd pool scrub <pool-name>

# 查看 PG 映射
ceph pg map <pg-id>
########################################################### 块存储 RBD 命令 ######################################################################
# 初始化 RBD Pool
rbd pool init <pool-name>

# 查看镜像
rbd ls -p <pool-name>
rbd info <pool-name>/<image-name>

# 创建/删除/调整大小
rbd create <pool-name>/<img> --size <MB>
rbd rm <pool-name>/<img>
rbd resize <pool-name>/<img> --size <MB> [--allow-shrink]

# 映射/取消映射块设备
rbd map <pool-name>/<img>
rbd unmap /dev/rbd0

# 快照（常用）
rbd snap create <pool-name>/<img>@<snap-name>
rbd snap ls <pool-name>/<img>
rbd snap protect <pool-name>/<img>@<snap>
rbd snap unprotect <pool-name>/<img>@<snap>
rbd snap rollback <pool-name>/<img>@<snap>
rbd snap rm <pool-name>/<img>@<snap>

# 克隆（从快照）
rbd clone <pool>/parent@snap <pool>/child
rbd flatten <pool>/child  # 解除克隆依赖

# 导入/导出镜像
rbd import <file> <pool>/<img>
rbd export <pool>/<img> <file>
########################################################## CephFS（文件存储） ####################################################################
# MDS 状态
ceph mds stat
ceph fs ls

# 创建文件系统（元数据池 + 数据池）
ceph fs new <fs-name> <meta-pool> <data-pool>

# 删除文件系统
ceph fs rm <fs-name> --yes-i-really-mean-it

# 挂载 CephFS
mount -t ceph <mon-ip>:6789:/ <mount-point> -o name=admin,secret=<key>
############################################################ 认证（Auth） #######################################################################
# 查看所有用户
ceph auth ls

# 创建用户（例：客户端用户）
ceph auth get-or-create client.<name> mon 'allow r' osd 'allow rwx pool=<pool>'

# 导出/导入 keyring
ceph auth get client.<name> -o /etc/ceph/ceph.client.<name>.keyring
ceph auth import -i /etc/ceph/ceph.client.<name>.keyring

# 删除用户
ceph auth del client.<name>
################################################## 服务与 Orchestration（cephadm/orch） ##########################################################
# 查看服务状态
ceph orch ls
ceph orch ps

# 扩容 MON/OSD/MGR
ceph orch apply mon <count>
ceph orch apply mgr <count>
ceph orch daemon add osd <host>:<device>

# 重启服务
ceph orch restart mon
ceph orch restart osd.<osd-id>
ceph orch restart mds

# 查看主机与磁盘
ceph orch host ls
ceph orch device ls
############################################################### 系统服务 #########################################################################
# 启动/停止/重启 MON/OSD/MGR
systemctl start ceph-mon@<host>
systemctl stop ceph-osd@<osd-id>
systemctl restart ceph-mgr@<host>

# 批量启停
systemctl start ceph-mon.target
systemctl start ceph-osd.target
systemctl start ceph-mgr.target
############################################################## 常用排错 ########################################################################
# 检查是否可安全下线 OSD
ceph osd safe-to-destroy <osd-id>

# 查看集群使用情况
ceph df
ceph osd df

# 查看 PG 状态与异常
ceph pg stat
ceph health detail

# 查看日志（journal）
journalctl -u ceph-osd@<osd-id> -f
journalctl -u ceph-mon@<host> -f
   """
    print(ceph_cmd)  

def print_docker_cmd():
    print("docker usage command:")
    docker_cmd = """
############################################################## 全局常用选项 ########################################################################

docker [OPTIONS] COMMAND
| 选项                    | 说明
| ----------------------- | -------------------------------------
| `-H, --host`            | 指定 Docker daemon 地址（如 tcp://、unix://）
| `--config`              | 指定客户端配置目录（默认 `~/.docker`）
| `--context`             | 使用指定的 Docker context
| `--debug`               | 开启调试模式
| `-v, --version`         | 查看 Docker 版本
| `--tls` / `--tlsverify` | 启用 TLS 通信

############################################################### 镜像相关 #########################################################################

拉取镜像
docker pull [OPTIONS] IMAGE[:TAG]
| 选项             | 说明
| ---------------- | -------------------
| `-a, --all-tags` | 拉取该镜像的所有 tag
| `--platform`     | 指定平台（如 linux/amd64）

docker images [OPTIONS]
| 选项        | 说明
| ----------- | ------------
| `-a`        | 显示所有镜像（含中间层）
| `-q`        | 只显示镜像 ID
| `--digests` | 显示 digest

docker build [OPTIONS] PATH
| 选项          | 说明
| ------------- | -------------
| `-t`          | 指定镜像名和 tag
| `-f`          | 指定 Dockerfile
| `--no-cache`  | 不使用缓存
| `--build-arg` | 传递构建参数

# 镜像保存到本地
docker save -o ./httpd-image.tar httpd:latest

# 本地镜像导入到docker
docker load -i ./httpd-image.tar

# 将运行中的容器制作成镜像
docker commit ContainerID centos7.9:sshd

# 查看本地镜像
docker image list

# 查看镜像相关帮助指令
docker image --help

# 查看镜像构建历史，--no-trunc：显示完整指令，不截断（强烈推荐）
docker history --no-trunc nginx:alpine

############################################################## 容器运行相关 #######################################################################

docker run（最重要）
docker run [OPTIONS] IMAGE [COMMAND]
| 选项        | 说明
| ----------- | ----------------------------------
| `-d`        | 后台运行
| `--rm`      | 容器退出后自动删除
| `--restart` | 重启策略（no / always / unless-stopped）

交互与终端
| 选项  | 说明
| ----- | -----------
| `-i`  | 保持 stdin 打开
| `-t`  | 分配伪终端
| `-it` | 常用组合
docker run -it centos /bin/bash

网络相关
| 选项         | 说明
| ------------ | ------------
| `-p`         | 端口映射（宿主机:容器）
| `--network`  | 指定网络
| `--name`     | 指定容器名
| `--hostname` | 指定主机名
docker run -d -p 8080:80 nginx

存储相关
| 选项          | 说明
| ------------- | ------------
| `-v`          | 绑定挂载（volume）
| `--mount`     | 新语法，更清晰
| `--read-only` | 容器只读
docker run -v /data:/app/data nginx

# 映射httpd的配置文件、自定义首页、日志配置到容器
docker run -d \\
  --name my-httpd \\
  -v /host/path/httpd.conf:/etc/httpd/conf/httpd.conf:ro \  # 只读映射主配置文件
  -v /host/path/index.html:/var/www/html/index.html \      # 映射自定义首页
  -v /host/path/log.conf:/etc/httpd/conf.d/log.conf:ro \    # 映射日志配置文件
  httpd:latest

资源限制
| 选项           | 说明
| -------------- | ------
| `-m`           | 内存限制
| `--cpus`       | CPU 核数
| `--cpu-shares` | CPU 权重
| `--pids-limit` | 进程数限制
docker run -m 512m --cpus=1 nginx

环境与安全
| 选项                       | 说明
| -------------------------- | ----------------
| `-e`                       | 设置环境变量
| `--env-file`               | 从文件加载变量
| `--user`                   | 指定运行用户
| `--privileged`             | 特权模式（⚠️慎用）
| `--cap-add` / `--cap-drop` | Linux capability

# 映射本地文件和端口到容器中
docker run -v /tmp/index.html:/usr/local/apache2/htdocs/index.html -d -p 8080:80 --name myweb httpd

# 查看所有容器（包括停止的）的名称和IP，格式化输出，只提取容器名称和 IP 地址
docker inspect -f '{{.Name}} - {{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' $(docker ps -aq)

# 只查看运行中的容器的名称和IP（更常用）
docker inspect -f '{{.Name}} - {{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' $(docker ps -q)

# 在容器中同时运行sshd和bash进程（进行中做好了ssh相关的配置）
docker run -itd centos7.9:sshd /bin/bash -c "/usr/sbin/sshd -D & exec /bin/bash"

# 容器相关指令帮助
docker run --help

############################################################## 网络相关 #######################################################################

docker run -p 8080:80 nginx

docker network ls

| 网络名    | 类型    | 作用
| --------- | ------- | -------
| `bridge`  | bridge  | 默认容器网络
| `host`    | host    | 使用宿主机网络
| `none`    | null    | 无网络
| `ingress` | overlay | Swarm 用

创建自定义子网+网关的独立网络
docker network create \\
  --driver bridge \\ 
  --subnet 172.20.0.0/16 \\
  --gateway 172.20.0.1 \\
  --dns 8.8.8.8 \\
  --ipv6 \\             
  --internal \\            
  my-net

查看网络内部结构
docker network inspect NETWORK-NAME

删除网络
docker network rm mynet

清理无用网络
docker network prune

启动容器时指定网络
docker run -d --network mynet --name web nginx

运行中的容器动态加入网络
docker network connect mynet web
一个容器可以同时在多个网络中

断开容器与网络
docker network disconnect mynet web

查看端口映射关系
docker port CONTAINER

进入容器测试网络
docker exec -it CONTAINER bash
ip a
ip route
ping

宿主机侧查看
ip link
brctl show
iptables -t nat -L -n

############################################################## 容器管理命令 #########################################################################

docker ps
| 选项 | 说明
| ---- | ------
| `-a` | 显示所有容器
| `-q` | 只显示 ID

docker stop / start / restart 容器

docker exec -it 容器 /bin/bash
| 选项 | 说明
| ---- | ----
| `-i` | 交互
| `-t` | 终端
| `-u` | 指定用户

############################################################## 日志与排错 #########################################################################

docker logs [OPTIONS] 容器
| 选项      | 说明
| --------- | --------
| `-f`      | 实时跟踪
| `--tail`  | 显示最后 N 行
| `--since` | 指定时间

排查网络、挂载、IP、环境变量的神器
docker inspect 容器

############################################################## 清理相关 #########################################################################

docker system prune
| 选项        | 说明
| ----------- | -----------
| `-a`        | 删除所有未使用镜像
| `--volumes` | 同时删除 volume

################################################################ 总结 ###########################################################################

Docker 常用选项本质就五类：
生命周期（-d --rm）
网络（-p --network）
存储（-v --mount）
资源限制（-m --cpus）
调试排错（logs exec inspect）
   """
    print(docker_cmd)  

def print_dd_cmd():
    print("dd usage command:")
    dd_cmd = """

# 用 dd 命令备份 MBR
dd if=/dev/sda of=/root/sda_mbr.img count=1 bs=512

bs=N：设置单次读入或单次输出的数据块（block）的大小为 N 个字节。当然也可以使用 ibs 和 obs 选项来分别设置。
ibs=N：单次读入的数据块（block）的大小为 N 个字节，默认为 512 字节。
obs=N：单次输出的数据块（block）的大小为 N 个字节，默认为 512 字节。
count=N：表示总共要复制 N 个数据块（block）

# 使用dd命令直接修改MBR最后两个字节(备份MBR后操作)
dd if=/dev/zero of=/dev/vda bs=1 seek=510 count=2 conv=notrunc
	seek=510：从输出文件的第510字节开始，即写入MBR的倒数两个字节。
	  seek=510K,如果这么写代表从文件的第510K字节开始
	count=2：指定写入两个字节。
	conv=notrunc：表示不截断输出文件，这样 dd 命令在写入两个字节时不会影响文件的其他部分。

#替换MBR中的分区表
dd if=/dev/zero of=/dev/vda bs=1 seek=446 count=64 conv=notrunc

# 将grub中的core.img替换为全0
dd if=/dev/zero of=/dev/vda bs=512 seek=1 count=2023

# 复制grub中的core.img文件
dd if=/dev/vda of=/core.img bs=512 skip=1 count=2023

# 向磁盘上写一个大文件, 来看写性能
dd if=/dev/zero of=testfile bs=1G count=2 oflag=direct 
  oflag=direct：绕过文件系统缓存，直接写入磁盘。
 
# 从磁盘上读取一个大文件, 来看读性能
dd if=testfile of=/dev/null bs=1G count=2 iflag=direct 
  iflag=direct：绕过缓存，直接从磁盘读取。

# 利用 /dev/urandom 进行格式化
dd if=/dev/urandom of=/dev/sda

# 制作启动盘
dd if=mycentos.iso of=/dev/sdb

# 备份 /dev/sda 盘
dd if=/dev/sda of=./sda.img
dd if=/root/sda.img of=/dev/sdb

# 使用 gzip 压缩算法配合 dd 命令来备份 /dev/sda 盘
dd if=/dev/sda | gzip > of=./sda.img.gz

# 更换 bzip2 压缩算法配合 dd 命令再来实现一遍上面示例的效果
dd if=/dev/sda | bzip2 > disk.img.bz2
bzip2 -dc /root/sda.img.gz | dd of=/dev/sdb

# 向磁盘指定的位置写入指定的数据
echo -n  "66666" | dd if=/dev/stdin of=/root/disk.img bs=1024 count=1 seek=513 conv=notrunc
	# 如果是向文件系统的data block中写入数据，需要重新挂载文件系统，或者执行以下命令查看效果
	sync
	  # 将修改同步到磁盘上
	echo 3 > /proc/sys/vm/drop_caches
	    # 本指令为清除内存中的缓存，包括页缓存（实际文件内容）、inode 缓存和目录项缓存,重新从磁盘读取数据
		1：清除页缓存（Page Cache），即文件的实际内容缓存。
		2：清除目录项和 inode 缓存（dentry 和 inode cache），即文件系统的元数据缓存。
		3：同时清除页缓存和目录项、inode 缓存。
   """
    print(dd_cmd)  

def print_awk_cmd():
    print("awk usage command:")
    awk_cmd = """
#例子
awk '{print $0}' file    #打印所有列
awk '{print $1}' file  #打印第一列
awk '{print $1, $3}' file   #打印第一和第三列
cat file | awk '{print $3, $1}'   #打印第三列和第一列，注意先后顺序。
cat file | awk '{print $3, $NF}' #打印第三列和最后一列
awk -F ":" '{print $1, $3}' /etc/passwd  #以“:”为分隔符分割列，然后打印第一列和第三列awk -F ":" '/root/ {print $0}' /etc/passwd #匹配有root的行 


#打印某列：
awk '{print $1}' filename

#使用分隔符打印某列：
awk -F',' '{print $2}' filename

#打印特定行：
awk 'NR==5' filename
#这将打印filename文件的第5行。

#打印特定行范围：
awk 'NR>=3 && NR<=5' filename
#这将打印filename文件的第3行到第5行。

#根据条件过滤行：
awk '$3 > 50 {print}' filename
#这将打印filename文件中第三列大于50的行。

#自定义输出格式：
awk '{printf "%-10s %-10s\n", $1, $2}' filename
#这将以指定的格式打印filename文件的第一列和第二列。

#去掉第一行
ps aux | awk 'NR >1 {print $0}'

#执行脚本文件：
awk -f script.awk filename
#这将执行名为script.awk的脚本文件对filename进行处理。


#awk语法格式
‘BEGIN { cmd; ... cmd; }   #读取文件之前的操作
            { cmd; ... cmd; }    #每一行都进行的操作
            { cmd; ... cmd; }    #每一行执行的第二个操作，会换一行输出
...                                      #以此类推
条件判断 || /regex/ { cmd; ... cmd; }    #匹配到的行进行的操作
...                                      #以此类推
END { cmd; ... cmd; }’      #读取文件之后进行的操作
   """
    print(awk_cmd)  

def print_sed_cmd():
    print("sed usage command:")
    sed_cmd = """
#替换文本：
sed 's/old_text/new_text/' filename

#全局替换：
sed 's/old_text/new_text/g' filename

#从指定行开始替换：
sed '3s/old_text/new_text/' filename

#从指定行范围替换：
sed '3,5s/old_text/new_text/' filename

#保存修改到原文件：
sed -i 's/old_text/new_text/' filename

#仅打印替换后的文本：
sed -n 's/old_text/new_text/p' filename

#使用正则表达式进行替换：
sed 's/regex_pattern/new_text/' filename

#删除行：
sed '/pattern_to_match/d' filename

# 删除空白的行
sed -i '/^$/d' tmp.txt

# Win文本文件转换成Linux文本文件
sed -i 's/\\r$//' windowsfile.txt

# 将文件中的 "\\" 替换为 "\\\\"
sed 's/\\\\/\\\\\\\\/g' filename

# 删除文本文件中每行以多个空格加|结尾的内容
sed -i 's/  *|$//' tmp.txt

# 将文本中所有行合并成一行，并用分号';' 分隔原来的每行内容
sed -i ':a;N;$!ba;s/\\n/;/g' tmp.txt
  1、 :a - 定义一个标签a
  2、 N - 将下一行内容追加到当前模式空间
  3、 $!ba - 如果不是最后一行，跳转到标签a（实现循环读取所有行）
  4、 s/\\n/;/g - 将所有换行符
   """
    print(sed_cmd)  

def print_ubuntu_cmd():
    print("ubuntu dpkg command usage:")
    ubuntu_cmd = """
#更新软件包列表：
sudo apt update
这会更新本地软件包索引，使系统能够获取到最新的软件包信息。

#升级已安装的软件包：
sudo apt upgrade
这会升级系统中已安装的所有软件包到最新版本。

#安装软件包：
sudo apt install package_name
用具体的软件包名称替换 package_name，可以安装指定的软件包。

#删除软件包：
sudo apt remove package_name
这会从系统中删除指定的软件包，但保留其配置文件。

#完全删除软件包：
sudo apt purge package_name
这会从系统中删除指定软件包及其相关的配置文件。

#搜索软件包：
apt search search_term
用具体的搜索词替换 search_term，可以搜索软件包。

#显示软件包信息：
apt show package_name
这会显示有关特定软件包的详细信息。

#列出已安装的软件包：
apt list --installed
这会列出系统中已安装的所有软件包。

#查看软件包中有哪些文件
dpkg -L package_name

#查看某个文件属于哪个软件包
dpkg -S file_name
   """
    print(ubuntu_cmd)  

def print_echo_cmd():
    print("echo usage command:")
    echo_cmd = """
# 输出红色文本
echo -e "\e[31mThis is red text\e[0m"

# 输出绿色文本
echo -e "\e[32mThis is green text\e[0m"

# 输出黄色文本
echo -e "\e[33mThis is yellow text\e[0m"

# 输出蓝色文本
echo -e "\e[34mThis is blue text\e[0m"

# 输出洋红色文本
echo -e "\e[35mThis is magenta text\e[0m"

# 输出青色文本
echo -e "\e[36mThis is cyan text\e[0m"

# 输出白色文本
echo -e "\e[37mThis is white text\e[0m"

# 输出彩色文本
echo -e "\e[91mThis is bright red text\e[0m"
echo -e "\e[92mThis is bright green text\e[0m"
echo -e "\e[93mThis is bright yellow text\e[0m"
echo -e "\e[94mThis is bright blue text\e[0m"
echo -e "\e[95mThis is bright magenta text\e[0m"
echo -e "\e[96mThis is bright cyan text\e[0m"
echo -e "\e[97mThis is bright white text\e[0m"

# 输出背景色
echo -e "\e[41mThis has red background\e[0m"
echo -e "\e[42mThis has green background\e[0m"
echo -e "\e[43mThis has yellow background\e[0m"
echo -e "\e[44mThis has blue background\e[0m"
echo -e "\e[45mThis has magenta background\e[0m"
echo -e "\e[46mThis has cyan background\e[0m"
echo -e "\e[47mThis has white background\e[0m"

#在这些示例中，\e[xm 是ANSI转义码，其中x是数字，代表不同的颜色和样式。例如，31表示红色，32表示绿色，33表示黄色，依此类推。\e[0m 用于重置颜色设置，以确保后续输出不受影响。
   """
    print(echo_cmd)  

def print_pam_cmd():
    print("pam usage :")
    pam_cmd = """
#########################
#模块类型（module-type）#
#########################
auth： 主要负责用户身份验证，包括检查用户名和密码是否匹配等。但是，并非仅限于用户名和密码，它还可以执行其他验证方式，如基于证书、指纹等。
account： 这一部分主要处理用户账号的状态，例如检查账号是否被禁用、过期等。
password： 负责用户密码的管理，包括密码的修改、过期策略等。
session： 这部分控制用户登录会话的行为，包括在用户登录时设置环境变量、挂载文件系统等。
-type： 表示因为缺失而不能加载的模块将不记录到系统日志,对于那些不总是安装在系统上的模块有用

#############
#control字段#
#############
required：如果模块返回失败，整个身份验证链将立即失败。这是最常见的控制字段，表示该模块的成功是必要的，如果失败则认证失败。
requisite：与required类似，但如果此模块失败，PAM会立即终止身份验证链，而不会执行后续的模块。如果模块成功，则身份验证链继续。
sufficient：
如果模块返回成功，PAM将立即返回成功，不会再执行后续的模块。
如果sufficient模块失败，就继续。
optional：此模块的成功或失败不会影响最终的身份验证结果。通常用于附加功能或日志记录。
include：允许在当前配置中包含其他PAM配置文件。这允许模块的重用和模块的共享。（auth对auth；account对account）
substack ：用于包含其他PAM配置文件中的规则。（auth对auth；account对account）

#######################
#required  VS  request#
#######################
required：
如果模块返回失败，整个身份验证链将立即失败，但是会继续执行后续的模块。
如果 required 模块成功，则身份验证链继续。

requisite：与 required 类似，
如果此模块失败，PAM 会立即终止身份验证链，而不会执行后续的模块。
如果模块成功，则身份验证链继续。

######################
#include VS  substack#
######################
处理方式：
substack：它将其他配置文件的规则插入到当前位置，并继续处理当前文件中的规则。
include：它将其他配置文件的规则完全替换当前位置的规则，并且不会再处理当前文件中的规则。
适用场景：
substack：适用于需要在当前位置插入其他规则，并且仍然需要继续处理当前文件中的规则的情况。常用于将常用的认证规则或会话规则模块化，并在多个 PAM 配置文件中共享和重用。
include：适用于完全替换当前位置的规则，通常用于将整个模块的规则替换为另一个文件中的规则，或者在不同的环境中切换不同的规则集。

##############
#密码安全策略#
##############
password   required      pam_cracklib.so try_first_pass retry=6 minlen=8 dcredit=-1 ucredit=-1 ocredit=-1 lcredit=-1 enforce_for_root
   """
    print(pam_cmd)  

def print_grub_cmd():
    grub_cmd = """

######################################## gurb映像的构成 ###############################################

grub1
+-----------------------------------------------------------------------+
| boot.img   |   core.img   |  |   |  modules   |   |  modules  |       |
| (stage1)   |  (stage1.5)  |  |   | (stage2)   |   |  (stage2) |       |
+-----------------------------------------------------------------------+
| 1 sector   | 2043 sectors    |           Partion 1            | 
|            |                 |                                |

core.img
+---------------------------------------------------------------------------------------------------------------------------+
| bootloader |  decompression  | compressed kernel image |   disk    |     mbr     |   filesystem  |  secondary bootloader  |
| stage1.5   |    code         |                         | drivers   |   partition |     module    |                        |
|            |                 |                         |  module   |    module   |               |                        |
+---------------------------------------------------------------------------------------------------------------------------+
|1 sector    |   uncompressed  |                         |      compressed                         |    bootloader stage2   |
|            |                 |                         |                                         |                        |


######################################## troubleshooting ###############################################

# 在MBR与MBR后面的空闲空间中安装grub，安装grub1与grub1.5 stage
grub2-install --boot-directory=/disk/boot /dev/vdb 
--boot-directory 一般不用手动指定，使用默认即可

# 创建grub.cfg文件
grub2-mkconfig -o /boot/grub2/grub.cfg

# grub.cfg文件丢失后进行修复，相关文件可以自动补全
grub > ls
grub > set root='hd0,msdos1'
grub > linux16 /vmlinuz-3.10.0-514.el7.x86_64 root=/dev/mapper/cl-root
grub > initrd16 /initramfs-3.10.0-514.el7.x86_64.img

# 手动进入救援模（将故障系统盘作为数据盘挂载到正常的Linux上，然后再将根切换到故障盘，前提是故障盘中的分区和根文件系统必须是正常的）
    mount /dev/vdb /mnt
    mount --bind /proc /mnt/proc
    mount --bind /dev /mnt/dev
    mount --bind /sys /mnt/sys
    chroot /mnt

# 大面积systemd服务启动报错
    1）在grub界面按e选择进入指定内核的编辑模式
    2）在linux16行末尾添加systemd.debug-shell=1，CRTL+x系统启动
    启用该参数后，在系统启动时，systemd 会在 tty9（即第 9 个终端）上启动一个 root 权限的 shell，不需要密码即可访问(Ctrl+Alt+F9)。
    通过 systemctl list-jobs 去分析什么服务导致getty@tty1.service没有启动
	getty@tty1.service 启动 tty1 进一步启动 login 程序

		
######################################## others ###############################################

# 查看mbr
dd if=/dev/sda of=/tmp/sda_mbr.img count=1 bs=512
hexdump -C /tmp/sda_mbr.img

# 设置50秒的倒计时
set timeout=50

# 默认按照menuentry的顺序启动对应的内核

# 设置默认启动条目
sudo grub2-set-default 'Linux Kernel 4.19.0'
# 对应grub.cfg中menuentry后面的引号中的内容
# 不能在menuentry中直接使用default来设置默认启动项

# efi模式下(GPT分区)grub.cfg文件存放路径
/boot/efi/EFI/redhat/grub.cfg

# grub设置密码
[root@node09 ~]# grub2-setpassword 
Enter password: 
Confirm password: 
[root@node09 ~]# 

# grub cmdline 向内核传递的常见相关参数解读
root=：指定根文件系统的位置。
ro：以只读方式挂载根文件系统。
quiet：禁用大部分启动信息输出。
splash：启用启动屏幕。
nomodeset：禁用内核模式设置（KMS）。
acpi=off：禁用ACPI（高级配置和电源接口）。
net.ifnames=0：禁用基于设备路径的网络接口命名规则，使网络接口使用传统的命名方式（例如 eth0、eth1），而不是基于硬件位置的名称（例如 enp0s3）。
consoleblank=600：设置控制台空闲600秒（10分钟）后屏幕变黑。
console=tty0：将内核消息输出到第一个虚拟控制台（通常是显示器上的文本控制台）。
console=ttyS0,115200n8：将内核消息输出到串行端口 ttyS0，波特率为115200，8个数据位，无校验位，1个停止位（115200n8）。
spectre_v2=off：禁用对Spectre v2漏洞的缓解措施。这些缓解措施通常用于防止通过分支预测漏洞进行的攻击。
nopti：禁用页表隔离（Page Table Isolation，PTI）功能，用于缓解Meltdown漏洞。这可能会提高性能，但会增加系统的安全风险。
crashkernel=auto：为崩溃转储保留内存。通常在发生系统崩溃时，用于转储内存内容以便于分析崩溃原因。
spectre_v2=retpoline：启用Retpoline（“Return Trampoline”）缓解措施来防止Spectre v2漏洞攻击。
init：参数指定内核启动后要运行的初始化程序（init process）。这个程序负责启动和管理系统的各个服务和进程。通常情况下，这个初始化程序是 init 或 systemd。
rd.break: 此参数回在启动过程中，中断chroot到真正的根文件系统，停留在初始的initramfs文件系统中，对于修复系统非常有用，如下所示，就可以进行系统修复操作了。
    mount -o remount,rw /sysroot
    mount --bind /dev /sysroot/dev (sys、proc等目录)
    chroot /sysroot
net.ifnames=0:这是用来禁用一致性网络设备命名法（predictable network interface names）,设置 net.ifnames=0 会禁用这种新命名方式，使系统恢复使用传统的 ethX 命名规则。
biosdevname=0:这是用来禁用 biosdevname 工具对网络接口名称的影响。biosdevname 是一个工具，它根据设备的 BIOS 或固件中的信息来命名网络接口，通常会生成类似 em1、p2p1 的接口名称。
设置 biosdevname=0 会禁用这种命名方式，避免 BIOS 层面的网络接口命名干扰,通常会结合 net.ifnames=0 一起使用。
   """
    print(grub_cmd)  

def print_initramfs_cmd():
    print("initramfs usage command:")
    initramfs_cmd = """
#查看initramfs
lsinitrd initramfs

#解压initramfs
/usr/lib/dracut/skipcpio initramfs-3.10.0-229.el7.x86_64.img | zcat | cpio -ivd

#手动创建initramfs
find . | cpio -o -H newc | gzip -9 > /tmp/test.img


#向initram中添加驱动
vi /etc/dracut.conf
# additional kernel modules to the default  
add_drivers+="xen-blkfront xen-netfront virtio_blk virtio_scsi virtio_net virtio_pci virtio_ring virtio"  
……     

dracut -f /boot/initramfs-2.6.32-573.8.1.el6.x86_64.img

# initramfs 中的init是载入initramfs文件并解压后自动执行的程序

# initramfs文件中的init实例:
[root@novlm mnt]# cat init 
#!/bin/bash
 
/bin/echo 'Welcome to self defined initramfs (Initramfs)!'

export PATH=/bin:/usr/bin:/usr/sbin
mount -n -t devtmpfs udev /dev
mount -t proc none /proc
mount -t sysfs none /sys
/bin/insmod /lib/virtio.ko
/bin/insmod /lib/virtio_ring.ko
/bin/insmod /lib/virtio_pci.ko
/bin/insmod /lib/virtio_blk.ko
/bin/insmod /lib/libcrc32c.ko
/bin/insmod /lib/xfs.ko

echo 'Starting Switch Root...'

/bin/mount /dev/vda3 /sysroot/
/bin/mount --bind /proc /sysroot/proc
/bin/mount --bind /dev /sysroot/dev
/bin/mount --bind /sys /sysroot/sys
exec chroot /sysroot/ /usr/lib/systemd/systemd
# 只需要补充完相关的驱动命令以及库文件，即可通过这段脚本启动我们真正的根文件系统

# 真实环境真正的根文件系统从grub cmdline中的root变量中读取

# mount 选项解读：
mount: 挂载一个文件系统。
-t sysfs: 指定要挂载的文件系统类型为 sysfs。
none: 表示没有特定的设备需要挂载，因为 sysfs 是一个虚拟文件系统，不依赖于物理设备。
/sys: 挂载点，表示将 sysfs 文件系统挂载到 /sys 目录。
真正的根挂载dev proc sys等内存文件系统之前需要先进行这些文件系统的挂载
init中的二进制文件建议写绝对路径（虽然导入PATH环境变量后也可以直接总变量中搜索二进制程序）
   """
    print(initramfs_cmd)  

def print_nova_cmd():
    print("nova usage command:")
    nova_cmd = """
			####################
			# nova相关组件简介 #
			####################
			
nova-api：用户通过 API 请求创建云主机。nova-api 接收请求并进行初步处理。
nova-scheduler：nova-api 将请求传递给 nova-scheduler。nova-scheduler 根据可用资源和调度策略选择一个合适的计算节点（compute node）来运行云主机。
nova-conductor：nova-scheduler 选择计算节点后，将任务信息传递给 nova-conductor。nova-conductor 负责与数据库交互，记录云主机的状态和其他相关信息，并将操作请求传递给相应的计算节点。
nova-compute：被选中的计算节点上的 nova-compute 组件接收到 nova-conductor 的请求，负责管理虚拟机的生命周期，如创建、删除、停止、启动等。它直接与虚拟化技术（如KVM、Xen等）进行交互，执行实际的虚拟机操作。
nova-network（已被Neutron取代）：负责管理网络资源，如分配IP地址、创建虚拟网络等。目前，大多数网络管理功能已经被更先进和灵活的Neutron组件所取代。
nova-novncproxy 和 nova-spicehtml5proxy：分别提供基于VNC和SPICE协议的远程控制台访问，允许用户通过浏览器远程管理虚拟机。
nova-consoleauth：负责验证和管理远程控制台访问的身份验证令牌。
nova-cert：处理与X.509证书相关的操作（例如EC2接口中的签名），目前已逐步被弃用。
nova-placement：跟踪和管理计算资源的分配和使用情况，为调度器提供资源信息和决策支持。

			################
			# nova常用指令 #
			################
# 查看所有计算节点主机
nova service-list

# 禁用计算节点（不让 nova 调度新虚拟机上来，原有虚拟机继续运行），老版本用nova cmd，新版本用openstack cmd
nova service-disable <主机名> nova-compute --reason "硬件维护"
openstack compute service set <主机名> nova-compute --disable --disable-reason "硬件维护"

# 起用计算节点，老版本用nova cmd，新版本用openstack cmd
nova service-enable <主机名> nova-compute
openstack compute service set <主机名> nova-compute --enable

# 查看所有zone
openstack availability zone list

# 磁盘挂载卸载
nova volume-detach ECS_ID DISK_ID
nova volume-attach NEW_ECS_ID DISK_ID

# 冷迁移虚拟机
nova migrate VM_ID
nova resize-confirm VM_ID  # 一般迁移完成后需要执行此步骤

# 手动选择一台主机
nova migrate VM_ID --host dsthost

# 热迁移虚拟机
nova live-migration VM_ID

# 查看虚拟机信息
nova show VM_ID
openstack server show VM_ID

# 查看主机操作记录
nova instance-action-list VM_ID

# 为虚拟机分配vnc连接
nova get-vnc-console VM_ID novnc

# 关闭虚拟机
nova stop VM_ID

# 调整虚拟机规格
nova resize-confirm VM_ID

			##################################
			# 合营资源池主机创建失败排障方法 #
			##################################

# 查看虚拟机 action 对应的 req_id
nova instance-action-list uuid 

# 根据 req_id 查看操作详情
nova –service-type compute-ext instance-action uuid req_id 

# nova-sheduler日志路径：
/var/log/fusionsphere/component/nova-scheduler/*

# 如果调度到pod信息，但在被级联层未查到虚拟机创建信息，查看nova-proxy日志：

#查询nova-proxy主节点：
cps template-instance-list --service nova nova-proxy00H

# nova-proxy日志路径:
/var/log/fusionsphere/component/nova proxy00H/*

#获取被级联层虚拟机uuid：
nova list --all-t [--deleted] --name uuid (级联层)
//[--deleted]查询环境中已经删除的虚机

#获取操作的req_id：
nova instance-action-list uuid (被级联层)

# 根据req_id获取操作详情：
nova --service-type compute-ext instance-action uuid (被级联层)  req_id

# 如果未调度到CNA节点，需要查看nova-scheduler或nova-conductor日志：
/var/log/fusionsphere/component/nova-scheduler/*
/var/log/fusionsphere/component/nova-conductor/*

# 如果调度到CAN节点，查看nova-compute日志：
/var/log/fusionsphere/component/nova-compute/*

# 查看专属云主机id对应的物理服务器主机名称
nova dec-host-list | grep 3fb888b6-7907-483e-bff9-79e94e7773e7（专属云主机ID）
   """
    print(nova_cmd)  

def print_cinder_cmd():
    print("cinder usage command:")
    cinder_cmd = """
# 查看卷详情
openstack volume show <volume-id>
cinder show <volume-id>

# 查询该卷的操作历史
grep <volume-id> /var/log/cinder/cinder-volume.log
zgrep <volume-id> /var/log/cinder/*.gz

-- 查看卷挂载过的服务器
SELECT * FROM volume_attachment WHERE volume_id = '<volume-id>';

-- 在 nova 数据库中查卷关联
SELECT * FROM block_device_mapping WHERE volume_id = '<volume-id>';

# 创建一个卷 
cinder create --display-name myvolume --size 10

# 删除一个卷
cinder delete <volume-id>

# 创建卷快照
cinder snapshot-create --display-name mysnap <volume-id>

# 查看快照列表
cinder snapshot-list

# 从快照创建卷
cinder create --snapshot-id <snapshot-id> --size 10

# 附加卷到实例
cinder attach <volume-id> <instance-id> <mountpoint>

# 卸载卷
cinder detach <volume-id>

# 修改卷名称或描述
cinder update --display-name newname --display-description "new description" <volume-id>

################################### tips #############################################

建议：使用 openstack 替代 cinder,现代 OpenStack 更推荐使用统一接口：
openstack volume list
openstack volume create
openstack volume delete
openstack snapshot create
   """
    print(cinder_cmd)  

def print_glance_cmd():
    print("glance usage command:")
    glance_cmd = """
# 创建私有镜像
glance --debug image-create --name "Michael_test" \
--container-format bare \
--disk-format raw \
--visibility private \
--protected False \
--property hw_qemu_guest_agent=yes \
--property os_type="linux" \
--property os_distro="Redhat" \
--property os_version="7.4" \
--property hw_vif_multiqueue_enabled=true \
--property ctcm_enabled=true \
--architecture x86_64 \
--property image_version="R1" \
--owner TEST_OWNER_ID \
--progress

# 获取后端存储信息
glance stores-info

# 同步镜像到后端存储
glance image-sync --dest_backend <存储后端名称> <镜像id>

# 给用户删除镜像的权利
glance image-update --protected False IMAGE_ID

# 上传镜像到后端存储中
glance image-upload --file CentOS7-40G.raw --progress --backend ceph_ssd 0b53da25-8f5a-435e-87a0-5fce0caf0987


# 修改镜像的标签
glance image-update --property __support_xen=true IMAGE_ID
glance image-update --property __support_kvm=true IMAGE_ID
glance image-update --property __support_highperformance=true 4IMAGE_ID

# 修改镜像拥有者
glance image-update --owner USER_ID IMAGE_ID

# 合营修改私有镜像磁盘属性
glance image-update  --min-disk 300 49431953-eabf-4d63-af49-d62e41635c47 

# 合营修改私有镜像写保护
glance image-update --protected=false <IMAGE_ID>


###############
#合营镜像制作示例#
###############
export OS_IMAGE_API_VERSION=1
glance image-create --owner eda9b53213884b49b3b96fc5f6a33730 --name "Anolis" --disk-format zvhd2 --container-format bare --min-disk 100 --min-ram 0 --is-public False --property __image_location=10.203.45.130:443:bj1-uds-public-image-bucket-001:Anolis --property __image_source_type=uds --property __os_type=Anolis --property __os_version="8" --property __lazyloading=true --property virtual_env_type=FusionCompute
glance image-create --owner eda9b53213884b49b3b96fc5f6a33730 --name "GPU Centos7-Gpu20220914 for G5" --disk-format zvhd2 --container-format bare --min-disk 40 --min-ram 0 --property __image_location=10.203.45.130:443:bj1-uds-public-image-bucket-001:Centos-Gpu20220914 --property __image_source_type=uds --property __os_type=Linux --property __platform="Linux" --property __os_version="Centos7" --property virtual_env_type=FusionCompute --property __imagetype=private --property __os_bit=64 --property __isregistered=true --property __os_feature_list='{"onekey_resetpasswd": "true"}' --property __support_kvm_gpu_type=V100_vGPU --property __account_code=Linux --property __lazyloading=true

+--------------------------------+----------------------------------------------------------+
| Property                       | Value                                                    |
+--------------------------------+----------------------------------------------------------+
| Property '__image_location'    | 10.203.45.130:443:bj1-uds-public-image-bucket-001:Anolis |
| Property '__image_source_type' | uds                                                      |
| Property '__isregistered'      | false                                                    |
| Property '__lazyloading'       | true                                                     |
| Property '__os_type'           | Anolis                                                   |
| Property '__os_version'        | 8                                                        |
| Property 'virtual_env_type'    | FusionCompute                                            |
| checksum                       | None                                                     |
| container_format               | bare                                                     |
| created_at                     | 2023-04-15T04:54:07.259802                               |
| deleted                        | False                                                    |
| deleted_at                     | None                                                     |
| disk_format                    | zvhd2                                                    |
| id                             | 417b24ec-6479-49dd-8839-a7620bb19713                     |
| is_public                      | False                                                    |
| min_disk                       | 100                                                      |
| min_ram                        | 0                                                        |
| name                           | Anolis                                                   |
| owner                          | eda9b53213884b49b3b96fc5f6a33730                         |
| protected                      | False                                                    |
| size                           | 0                                                        |
| status                         | queued                                                   |
| updated_at                     | 2023-04-15T04:54:07.259814                               |
| virtual_size                   | None                                                     |
+--------------------------------+----------------------------------------------------------+

export OS_IMAGE_API_VERSION=2
touch 417b24ec-6479-49dd-8839-a7620bb19713.zvhd2
glance image-upload 417b24ec-6479-49dd-8839-a7620bb19713 --file 417b24ec-6479-49dd-8839-a7620bb19713.zvhd2 
glance image-update --protected false --property __platform=linux --property __imagetype=private --property __os_bit=64 --property __isregistered=true 417b24ec-6479-49dd-8839-a7620bb19713
glance image-update --property __support_xen=true 417b24ec-6479-49dd-8839-a7620bb19713
glance image-update --property __support_kvm=true 417b24ec-6479-49dd-8839-a7620bb19713
glance image-update --property __support_highperformance=true 417b24ec-6479-49dd-8839-a7620bb19713

glance image-update --owner 08faa3231302a07f2f76c01101619dd2 417b24ec-6479-49dd-8839-a7620bb19713
glance image-update --owner eda9b53213884b49b3b96fc5f6a33730 417b24ec-6479-49dd-8839-a7620bb19713


BJ-AZ01-SRV-CascadingOpenstack-001:/home/fsp # glance image-show fc86f110-c36a-4c69-aba9-698f7ee30209
BJ-AZ01-SRV-CascadingOpenstack-001:/home/fsp # glance image-show 417b24ec-6479-49dd-8839-a7620bb19713
BJ-AZ01-SRV-CascadingOpenstack-001:~ # glance image-show 417b24ec-6479-49dd-8839-a7620bb19713

# 北京2资源池切换私有镜像无法选中问题，可能是私有镜像中有EFI分区，需要给镜像添加uefi标签
glance image-update --property hw_firmware_type=uefi <image-id>
glance image-update --remove-property  hw_firmware_type <image-id>	//删除标签
   """
    print(glance_cmd)  


def print_keepalived_cmd():
    keepalived_cmd = """
############################## DESCRIPTION ##################################

Keepalived 最初是为 LVS（Linux Virtual Server）设计的，用于实现主备热备（例如主服务器宕机后自动切换到备用服务器）。
它现在也常用于与 Nginx、HAProxy、Redis、MySQL 等服务结合，实现 VIP 的自动漂移和服务不中断。

核心功能组成：
| 模块                                           | 作用说明
| ---------------------------------------------- | -------------------------------------------------
| **VRRP（Virtual Router Redundancy Protocol）** | 实现 IP 浮动（Virtual IP，VIP）和主备切换，是 Keepalived 的核心模块。
| **Health Check（健康检查）**                   | 检测本地服务是否存活，如 Nginx、HAProxy、MySQL 等。可自定义脚本进行检测。
| **LVS管理**（可选）                            | 管理 Linux 内核中的 LVS 虚拟服务器功能（较老的架构中常用）。

############################### instance ####################################

vip 192.168.2.200
node01 eth1 ip 192.168.0.1
node02 eth1 ip 192.168.0.2

[root@ct7_node01 ~]# yum install  keepalived -y
[root@ct7_node02 ~]# yum install  keepalived -y
[root@ct7_node01 keepalived]# cp /etc/keepalived/keepalived.conf /etc/keepalived/keepalived.conf.bak
[root@ct7_node01 keepalived]# echo > /etc/keepalived/keepalived.conf
[root@ct7_node01 keepalived]# vi /etc/keepalived/keepalived.conf

****** node01 config *******
vrrp_instance VI_1 {
    state MASTER  # 备机上写为 BACKUP
    interface eth1
    virtual_router_id 51
    priority 100  # 备机写 90
    advert_int 1
    authentication {
        auth_type PASS
        auth_pass 1234
    }
    virtual_ipaddress {
        192.168.2.200
    }
}

***** node02 config******

vrrp_instance VI_1 {
    state BACKUP  # 备机上写为 BACKUP
    interface eth1
    virtual_router_id 51
    priority 90  # 备机写 90
    advert_int 1
    authentication {
        auth_type PASS
        auth_pass 1234
    }
    virtual_ipaddress {
        192.168.2.200
    }
}

[root@ct7_node01 keepalived]# systemctl start keepalived

############################# verification ##################################

ip a 进行查看，vip 地址在两台主机上都会以子接口的方式显示，关闭其中任何一台主机上的 eth1 网口，vip 都可以 ping 通

3: eth1: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP group default qlen 1000
    link/ether 74:52:01:01:01:02 brd ff:ff:ff:ff:ff:ff
    inet 192.168.2.1/24 brd 192.168.2.255 scope global eth1
       valid_lft forever preferred_lft forever
    inet 192.168.2.200/32 scope global eth1
       valid_lft forever preferred_lft forever
    inet6 fe80::7652:1ff:fe01:102/64 scope link 
       valid_lft forever preferred_lft forever
	   	   
arp -n | grep 200
可以看到 192.168.2.200 对应的 HWaddress 会在 node01 和 node02 两台机器上的 eth1 网卡之间来回切换

############################### caution ####################################

1、默认情况下，keepalived 要求绑定的接口（如 eth1）上至少有一个 非VIP 的已有 IP 地址，用于发送 VRRP 包，否则它会直接退出。

2、master 挂掉后 vip 会漂移到 backup 上 ，master 恢复后 vip 会漂回到 master 上


配置文件参数逐项解读：
| 参数                   | 含义
| ---------------------- | -------------------------------------------------------------------
| `vrrp_instance VI_1`   | 定义一个 VRRP 实例，`VI_1` 是实例名称（可自定义）。一个实例表示一组主备切换逻辑。
| `state MASTER`         | 当前节点初始状态。可为 `MASTER`（主）或 `BACKUP`（备）。Keepalived 会根据优先级等实际情况动态决定谁是主。
| `interface eth0`       | 指定用于绑定 VIP 的网卡接口。这里为 `eth0`，也可写为 `ens33`、`enp3s0` 等别的拥有IP地址的网卡名。
| `virtual_router_id 51` | VRRP 组标识符，同一组中的主备必须保持一致。值范围是 `0–255`，多个 VRRP 实例不能冲突。
| `priority 100`         | 优先级（数值越大越优先）。通常主节点设高值如 `100`，备节点设低值如 `90`。
| `advert_int 1`         | VRRP 通告间隔时间，单位为秒。主节点每隔这个时间广播一次“我还活着”。
| `authentication`       | 验证配置，防止不受信节点加入 VRRP 组。可选 `PASS`（密码）或 `AH`（IPSec AH认证）。
|   └── `auth_type PASS` | 使用明文密码认证方式。
|   └── `auth_pass 1234` | 明文密码（主备节点需一致）。
| `virtual_ipaddress`    | 指定要绑定的虚拟 IP 地址。支持多个 VIP（换行写多个 IP）。VIP 会自动添加到指定接口。

高级参数（可选）：
| 参数                | 含义                                             
| ------------------- | ----------------------------------------------
| `track_script`      | 指定自定义脚本用于健康检查，脚本返回非0表示故障，会自动降权。
| `nopreempt`         | 对于 BACKUP 节点，即使检测到 MASTER 掉线也不自动提升为主，适合双主避免抖动。
| `garp_master_delay` | MASTER 在切换为主之后延迟发送 GARP 报文的时间（防止网络不一致）。

############################### advance ####################################

下面是一个完整的示例，展示如何使用 Keepalived + Nginx 实现高可用的 Web 服务（主备模式 + VIP 浮动）。
./mytool.py --show keepalived_nginx
   """
    print(keepalived_cmd) 


def print_keepalived_nginx_cmd():
    keepalived_nginx_cmd = """
############################## DESCRIPTION ##################################
主机 A：192.168.1.101，作为 MASTER
备机 B：192.168.1.102，作为 BACKUP
虚拟IP（VIP）：192.168.1.100
使用 eth0 网卡
检查 Nginx 是否正常运行，异常时自动切换

########################### 主节点（MASTER）配置 ###########################

文件路径：/etc/keepalived/keepalived.conf

vrrp_script chk_nginx {
    script "/etc/keepalived/check_nginx.sh"
    interval 2
    weight -10
}

vrrp_instance VI_1 {
    state MASTER
    interface eth0
    virtual_router_id 51
    priority 100
    advert_int 1
    authentication {
        auth_type PASS
        auth_pass 1234
    }
    virtual_ipaddress {
        192.168.1.100
    }
    track_script {
        chk_nginx
    }
}

########################### 备节点（MASTER）配置 ############################

唯一不同是 state 和 priority：

vrrp_script chk_nginx {
    script "/etc/keepalived/check_nginx.sh"
    interval 2
    weight -10
}

vrrp_instance VI_1 {
    state BACKUP
    interface eth0
    virtual_router_id 51
    priority 90
    advert_int 1
    authentication {
        auth_type PASS
        auth_pass 1234
    }
    virtual_ipaddress {
        192.168.1.100
    }
    track_script {
        chk_nginx
    }
}

########################### nginx 检查脚本 ################################

检查脚本 /etc/keepalived/check_nginx.sh

#!/bin/bash
if ! pidof nginx > /dev/null; then
    exit 1
else
    exit 0
fi
该脚本用于检测 Nginx 是否运行。失败会触发优先级下降。

chmod +x /etc/keepalived/check_nginx.sh

########################### 启动流程 ######################################

确保两台机器都已安装并启动 nginx
两台机器都安装 keepalived
将配置文件放入 /etc/keepalived/keepalived.conf
启动服务：
systemctl enable keepalived
systemctl start keepalived

############################ verification ################################

访问 http://192.168.1.100，确认正常响应；
停止主机 A 上的 nginx：
systemctl stop nginx
继续访问 http://192.168.1.100，确认正常响应；

############################# advance ####################################

如需要 LVS 模式、双主模式或使用双网卡的配置示例。
./mytool.py --show LVS

   """
    print(keepalived_nginx_cmd) 

def print_shadow_cmd():
    shadow_cmd = """

在 Linux 系统中，/etc/shadow 文件是存储用户密码哈希及相关安全信息的关键文件，用于增强系统安全性

############################### overview ####################################

文件中每一行对应一个用户的安全信息，每行通过冒号 : 分割为 9 个字段，格式如下：

    用户名:密码哈希:最后修改时间:最小修改间隔:最大有效期:警告期:不活动期:过期时间:保留字段

############################# 各字段详细解读 #################################

1、用户名
  与 /etc/passwd 中的用户名一一对应，用于标识系统中的用户（如 root、user1）。
2、密码哈希
	存储用户密码经过加密算法处理后的哈希值（而非明文）。
	常见格式：$id$salt$hash，其中：
 		$id 表示加密算法（1 为 MD5，5 为 SHA-256，6 为 SHA-512，推荐使用 SHA-512）；
 		$salt 是随机生成的盐值（增强哈希安全性，防止彩虹表破解）；
 		$hash 是密码与盐值结合后的哈希结果。
	特殊值：
 		若为 * 或 !，表示该用户无法通过密码登录（可能用于系统账户或临时锁定）；
 		若为空（即 ::），表示该用户无密码即可登录（极不安全，不建议）。
3、最后修改时间
  密码最后一次被修改的日期，以 Unix 时间戳 表示（即从 1970 年 1 月 1 日 00:00:00 到该日期的天数）。
	示例：若值为 19500，表示最后修改时间是 1970-01-01 + 19500 天（可通过 date -d "1970-01-01 + 19500 days" 转换为具体日期）。
4、最小修改间隔
  密码修改后，至少需要等待多少天才能再次修改（单位：天）。
	默认为 0，表示无限制；
	若设为 7，则 7 天内不能重复修改密码（防止频繁变更）。
5、最大有效期
  密码的有效期（单位：天），超过此天数后必须修改密码，否则账户可能被锁定。
	默认为 99999（约 273 年，相当于无限制）；
	若设为 90，则 90 天后必须更新密码。
6、警告期
  密码过期前，系统开始提醒用户修改密码的天数（单位：天）。
	若设为 7，则过期前 7 天，用户登录时会收到 “密码即将过期” 的警告。
7、不活动期
  密码过期后，账户仍可登录的宽限天数（单位：天）。
	若最大有效期为 90 天，不活动期设为 14，则密码过期后 14 天内仍可登录（但需立即修改密码），超过 14 天账户被锁定。
8、过期时间
  账户彻底失效的日期（Unix 时间戳），过期后无论密码是否有效，账户都无法登录。
	常用于临时账户（如访客账户），到期自动禁用；
	若为 0 或空，表示账户永久有效。
9、保留字段
  预留字段，目前无实际用途（为未来扩展保留）。


############################### instance ####################################

user1:$6$abc123$xyz789:19500:7:90:14:7:19600:
  用户名：user1
  密码哈希：使用 SHA-512 算法（$6$），盐值为 abc123，哈希结果为 xyz789
  最后修改时间：19500 天（约 2023 年 10 月）
  最小修改间隔：7 天（7 天内不能重复改密码）
  最大有效期：90 天（90 天后必须改密码）
  警告期：14 天（过期前 14 天提醒）
  不活动期：7 天（过期后 7 天内仍可登录）
  过期时间：19600 天（约 2024 年 1 月，之后账户失效）

############################### advance ####################################

1、若为 * 或 !，表示该用户无法通过密码登录（可能用于系统账户或临时锁定）；
2、若为空（即 ::），表示该用户无密码即可登录（极不安全，不建议）。
	单用户改密码异常的时候，这个方法非常好用
	一般OS没有对此进行限制，如果无法登录修改/etc/pam.d/login文件
   """
    print(shadow_cmd) 

def print_docker_image_cmd():
    docker_image_cmd = """
docker inspect docker.io/library/centos:centos7.9.2009
用来查看 Docker 镜像在底层的完整元数据信息，

############################################################## 镜像基础标识信息 #####################################################################

Id：镜像的唯一标识符（短 ID，完整 ID 更长），用于在本地系统中唯一定位该镜像。
Digest：镜像的哈希摘要（基于 sha256 算法），用于验证镜像的完整性，确保镜像传输或存储过程中未被篡改。
RepoTags：镜像的仓库标签，格式为「仓库地址 / 镜像名：标签」，此处明确该镜像来自官方仓库 docker.io/library/centos，标签为 centos7.9.2009（对应具体 CentOS 版本）。
RepoDigests：镜像的仓库摘要列表，关联镜像在远程仓库的哈希标识，可通过摘要精准拉取镜像，避免标签冲突。


############################################################## 镜像创建与基础属性 #####################################################################

Created：镜像的创建时间（UTC 时间），此处为 2021-09-15T18:20:23.99863383Z。
Parent：父镜像 ID，此处为空字符串，说明该镜像是基础镜像（无依赖的父镜像）。
Architecture：镜像支持的 CPU 架构，此处为 amd64（即 x86_64 架构，主流服务器 / 桌面端架构）。
Os：镜像对应的操作系统，此处为 linux（CentOS 是 Linux 发行版）。
Size / VirtualSize：镜像的实际大小（约 211MB），两者数值一致说明该镜像无共享层，VirtualSize 是包含共享层的逻辑大小，此处无共享层故与实际大小相同。


############################################################## 容器运行配置（Config） #################################################################

该模块定义了基于该镜像启动容器时的默认配置：
Env：容器内的环境变量，此处仅配置了系统 PATH（指定命令查找路径），确保容器内可正常执行系统命令。
Cmd：容器启动时的默认命令，此处为 ["/bin/bash"]，即启动容器后默认进入 bash 交互终端。如果你在 docker run 后面指定了命令，这个会被覆盖。
Labels：镜像的标签元数据，用于归类和描述镜像，包含镜像名称、供应商、许可证、构建日期等信息（同时兼容 org.label-schema 和 org.opencontainers 两个标签规范）。
User：容器默认运行的用户，此处为空字符串，默认使用 root 用户运行。


############################################################## 存储驱动与根文件系统 ####################################################################

GraphDriver：镜像在磁盘上的真实存储方式
	使用的是 overlay / overlay2（Linux 系统主流容器存储驱动，基于联合文件系统，高效实现镜像分层存储）
	UpperDir：上层目录，当前镜像/容器的可写层
	WorkDir：工作目录
	路径在 /var/lib/containers
RootFS：镜像的根文件系统信息，
	Type 为 layers（说明镜像采用分层存储架构）
	Layers 中是镜像分层的哈希标识，此处仅 1 个分层（基础镜像通常只有 1 层），分层存储可实现镜像复用，减少磁盘占用。


############################################################## 镜像构建历史 #########################################################################

记录了镜像构建时的步骤（Dockerfile 中的每一行）：
	ADD file:...: 这是最大的动作，向镜像中添加了 CentOS 的根文件系统。
	LABEL: 添加了一些元数据（如厂商、版本、授权协议）。
	CMD: 设置默认启动命令。
注意：后两步标注了 "empty_layer": true，因为它们只修改了元数据，不增加文件系统的大小。


############################################################## 其他辅助信息 #########################################################################

Version：兼容的 Docker 版本（20.10.7），这个不是你宿主机 Docker 版本，而是构建该镜像时使用的 Docker 版本
ManifestType：镜像清单类型，此处为 application/vnd.docker.distribution.manifest.v2+json（Docker V2 版本清单格式，主流镜像仓库采用）。
Labels：与 Config 中的 Labels 一致，是镜像标签的顶层暴露，便于快速查看。
NamesHistory：镜像的标签历史，记录该镜像曾使用过的仓库标签，此处仅保留当前标签。


############################################################## 关注点 #########################################################################

| 关注点       | 对应字段
| ------------ | -----------------
| 镜像是否可信 | RepoDigests
| 默认怎么启动 | Config.Cmd
| 能不能跑     | Architecture / Os
| 镜像大小     | Size / RootFS
| 构建过程     | History
| 底层存储     | GraphDriver

   """
    print(docker_image_cmd) 

def print_docker_file_cmd():
    docker_file_cmd = """

Dockerfile 是一个用来构建 Docker 镜像的文本脚本，里面按顺序写明了：这个镜像从哪里来 → 安装什么 → 拷贝什么 → 如何启动
本质上：Dockerfile = 镜像构建过程的“自动化说明书”

######################################################## Dockerfile 的基本结构 ###################################################################
一个典型 Dockerfile 长这样：

FROM centos:7
LABEL maintainer="admin@example.com"
RUN yum -y install nginx
COPY nginx.conf /etc/nginx/nginx.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
构建顺序是 自上而下，不可跳过。

######################################################## Dockerfile 常用指令详解 #################################################################

FROM <image>-必须是第一条，指定基础镜像，决定了 RootFS 的初始内容。
WORKDIR <path>-相当于 cd，若目录不存在会自动创建。
COPY <host-path> <image-path>-仅做文件拷贝，行为可控、透明。
RUN <command>-在构建镜像阶段执行命令，会生成一个新的镜像层，结果会被永久写入镜像，非常影响镜像体积。
ENV <name> <value>-环境变量，构建时、运行时都有效，会进入容器环境。
EXPOSE <port-number>-声明端口，只是声明，不会真正监听端口，真正映射靠：docker run -p 8080:80 nginx。
USER <user-or-uid>-此指令为所有后续指令设置默认用户，避免 root 运行应用，增强安全性。
CMD ["<command>", "<arg1>"]-容器启动时执行“默认启动命令”，只能有一个（后面的会覆盖前面的），可被 docker run 覆盖。
ENTRYPOINT ["docker-entrypoint.sh"]- 强约束启动命令，不容易被覆盖。

CMD vs ENTRYPOINT：
| 对比项      | CMD     | ENTRYPOINT
| ----------- | ------- | ----------
| 是否可被覆盖|  容易   |  不容易
| 作用        | 默认参数| 固定入口

Dockerfile 参考文档：https://docs.docker.com/reference/dockerfile

####################################################### Dockerfile 与镜像分层的关系 ###############################################################

FROM centos:7        # layer 1
RUN yum install vim  # layer 2
COPY a.txt /opt      # layer 3
RUN echo hello       # layer 4

最终镜像结构：
Layer 4
Layer 3
Layer 2
Layer 1 (RootFS)

Dockerfile = overlay2 层的生成说明书

############################################################## instance ########################################################################

构建一个 CentOS 7 + Nginx 的镜像

目录结构:
docker-nginx-demo/
├── Dockerfile
└── index.html

[root@fedora41 ~]# cat Dockerfile
# 1. 指定基础镜像
FROM centos:7
# 2. 镜像元信息
LABEL maintainer="admin@example.com"
# 3. 安装 nginx
RUN yum install -y epel-release \\
    && yum install -y nginx \\
    && yum clean all \\
    && rm -rf /var/cache/yum
# 4. 拷贝网页文件到 nginx 默认目录
COPY index.html /usr/share/nginx/html/index.html
# 5. 声明端口（只是说明）
EXPOSE 80
# 6. 容器启动命令
CMD ["nginx", "-g", "daemon off;"]


构建镜像:
docker build -t mynginx:1.0 ./

运行容器:
docker run -d -p 8080:80 --name nginx-demo mynginx:1.0

验证：
curl localhost:8080
"""
    print(docker_file_cmd) 

def print_docker_docker0_cmd():
    docker_docker0_cmd = """

docker0 是 Docker 在单机环境下提供的默认桥接网络，通过 Linux bridge + veth + iptables NAT，实现容器之间以及容器到外部网络的通信
############################################################## overview ########################################################################
[root@fedora]# ip a
...
3: docker0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default 
    link/ether 02:42:6a:e4:59:64 brd ff:ff:ff:ff:ff:ff
    inet 172.17.0.1/16 brd 172.17.255.255 scope global docker0
       valid_lft forever preferred_lft forever
    inet6 fe80::42:6aff:fee4:5964/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
5: veth7c6897c@if4: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue master docker0 state UP group default 
    link/ether 82:63:f7:14:11:9c brd ff:ff:ff:ff:ff:ff link-netnsid 0
    inet6 fe80::8063:f7ff:fe14:119c/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
7: veth6bef225@if6: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue master docker0 state UP group default 
    link/ether 3e:79:06:bb:6b:1f brd ff:ff:ff:ff:ff:ff link-netnsid 1
    inet6 fe80::3c79:6ff:febb:6b1f/64 scope link proto kernel_ll 
       valid_lft forever preferred_lft forever
[root@fedora]# brctl show
bridge name	bridge id		STP enabled	interfaces
docker0		8000.02426ae45964	no		veth6bef225
							veth7c6897c

############################################################ docker0 是什么 ######################################################################

docker0 是 Docker 在 Linux 主机上默认创建的一张网桥（bridge），用于：
	* 连接 同一台宿主机上的容器
	* 作为 容器访问外部网络的中转点
	* 实现容器之间的 二层通信 + 三层转发
本质：
	docker0 = Linux bridge + NAT + iptables 规则

####################################################### docker0 什么时候创建 #####################################################################

当 Docker daemon 启动时，如果你 没有显式指定网络配置，就会：
1、创建一个 Linux bridge：docker0
2、给它分配一个私有 IP（通常是 172.17.0.1/16）
3、设置一整套 iptables 规则（SNAT、FORWARD、隔离）

验证方法：
ip addr show docker0
brctl show

######################################################## docker0 的典型网络结构 ##################################################################

                 外部网络
                    |
              [ 宿主机 eth0 ]
                    |
               ┌──────────┐
               │   NAT    │  ← iptables
               └──────────┘
                    |
               [ docker0 ]
               172.17.0.1
            ┌───────┼────────┐
            │       │        │
          veth0   veth1    veth2
            │       │        │
           容器A   容器B    容器C
        172.17.0.2  .3        .4

	   
##################################################### 容器是如何“接入” docker0 ####################################################################

每启动一个使用 bridge 网络模式 的容器，Docker 会：

1、创建一对 veth pair
    vethxxxx  <——>  eth0（容器内）
2、一端放入容器的 network namespace
3、另一端挂到 docker0 网桥上
4、给容器分配 IP、网关、路由

######################################################### docker0 网络通信原理 ###################################################################

1、容器 ↔ 容器（同宿主机）
   容器A → docker0 → 容器B
    * 通过 docker0 二层转发
    * 无需 NAT
    * 性能接近本地网络
	  
2、容器 → 宿主机
   容器A → docker0 → 宿主机eth0
	
3、容器 → 外网（最关键）
   容器A → docker0 → 宿主机eth0 → docker0 → 容器A
    1、容器发包 → docker0
    2、iptables 做 SNAT（MASQUERADE）
    3、从宿主机网卡发出
    4、回包再被反向映射回容器
	查看 NAT 规则：
	    iptables -t nat -L -n
	常见规则类似：
	    MASQUERADE  all  --  172.17.0.0/16  !172.17.0.0/16
	
4、外部访问容器（端口映射）
   默认 外部是不能直接访问容器 IP 的，只能通过端口映射：
	    docker run -p 8080:80 nginx
	iptables 做了什么：
	    * DNAT：宿主机 8080 → 容器 80
	    * FORWARD 放行流量

############################################################## caution #########################################################################

Q1：为什么关闭 iptables 容器就上不了网？
A：docker0 严重依赖 iptables 做 NAT

Q2：docker0 能不能换网段？
A:可以，修改 Docker daemon 配置：
{
  "bip": "192.168.100.1/24"
}
然后重启 Docker。
   """
    print(docker_docker0_cmd) 

def print_linux_route_cmd():
    linux_route_cmd = """

将Linux主机配置成路由器的方法
以下案例为将centos7.9的liux机器配置成路由器的详细步骤
机器环境介绍：
这访问互联网用的接口是eth0，ip是192.168.122.93/24，用于让别的机器通过这个机器上网的接口是eth1，ip是192.168.2.2/24

########################################################### 开启内核 IP 转发 #####################################################################

1. 临时开启（立即生效，重启后失效）
echo 1 > /proc/sys/net/ipv4/ip_forward
# 验证是否开启（输出1则成功）
cat /proc/sys/net/ipv4/ip_forward

2. 永久开启（重启后仍生效）
vi /etc/sysctl.conf
net.ipv4.ip_forward = 1
sysctl -p

############################################### 配置 iptables NAT 转发规则（实现内网上网） ##########################################################

1. 停止并禁用 firewalld
# 停止firewalld
systemctl stop firewalld
# 禁止开机自启
systemctl disable firewalld
# 验证状态（输出inactive则成功）
systemctl status firewalld


2. 安装并启动 iptables-services
# 安装（若已安装则跳过）
yum install -y iptables-services
# 启动iptables
systemctl start iptables
# 开机自启
systemctl enable iptables


3. 配置 NAT 转发规则（核心）
添加源地址转换（SNAT） 规则，将内网 192.168.2.0/24 的数据包，通过 eth0 的公网（内网）IP 做地址转换后访问外网，同时允许转发和相关连接：
# 清空原有iptables规则（避免冲突，谨慎操作：若机器已有其他iptables规则，需跳过此步）
iptables -F
iptables -t nat -F

# 1. 允许nat表中eth0的出站流量做SNAT转换（核心规则）
iptables -t nat -A POSTROUTING -s 192.168.2.0/24 -o eth0 -j SNAT --to-source 192.168.122.93

# 2. 允许内核转发所有合法的连接（INPUT/OUTPUT/FORWARD链放行）
iptables -A FORWARD -i eth1 -o eth0 -j ACCEPT
iptables -A FORWARD -i eth0 -o eth1 -m state --state RELATED,ESTABLISHED -j ACCEPT
iptables -P FORWARD ACCEPT

# 3. 保存iptables规则（重启后不丢失）
service iptables save
# 验证规则（查看nat表POSTROUTING链，能看到上述SNAT规则则成功）
iptables -t nat -L -n --line-number


iptables 规则说明：
-s 192.168.2.0/24：匹配内网 192.168.2.0/24 网段的所有机器
-o eth0：指定数据包从 eth0 口出站
SNAT --to-source 192.168.122.93：将内网数据包的源 IP 替换为 eth0 的 IP（192.168.122.93），实现外网识别
第二条 FORWARD 规则：允许外网的响应数据包从 eth0 回到 eth1，保证 TCP 连接正常。

############################################################# 客户机器配置 #######################################################################

配置默认路由
ip route del default via 192.168.2.2

############################################################## caution #########################################################################

1、客户机用公网DNS即可，无需将路由器单独再配置DNS服务
2、可以通过抓包验证

客户机器
[root@ct7_node01 ~]# ping baidu.com
PING baidu.com (124.237.177.164) 56(84) bytes of data.
64 bytes from 124.237.177.164 (124.237.177.164): icmp_seq=1 ttl=49 time=16.3 ms
64 bytes from 124.237.177.164 (124.237.177.164): icmp_seq=2 ttl=49 time=16.0 ms

路由器机器
[root@ct7_node02 ~]# tcpdump -i eth1 -nvv udp port 53 
tcpdump: listening on eth1, link-type EN10MB (Ethernet), capture size 262144 bytes
13:52:06.677539 IP (tos 0x0, ttl 64, id 41811, offset 0, flags [DF], proto UDP (17), length 55)
    192.168.2.1.46629 > 8.8.8.8.domain: [bad udp cksum 0xd2ed -> 0x8816!] 44395+ A? baidu.com. (27)
13:52:06.723772 IP (tos 0x0, ttl 105, id 48946, offset 0, flags [none], proto UDP (17), length 119)
    8.8.8.8.domain > 192.168.2.1.46629: [udp sum ok] 44395 q: A? baidu.com. 4/0/0 baidu.com. A 124.237.177.164, baidu.com. A 111.63.65.103, baidu.com. A 111.63.65.247, baidu.com. A 110.242.74.102 (91)
13:52:06.740854 IP (tos 0x0, ttl 64, id 41825, offset 0, flags [DF], proto UDP (17), length 74)
    192.168.2.1.44071 > 8.8.8.8.domain: [bad udp cksum 0xd300 -> 0xf672!] 38416+ PTR? 164.177.237.124.in-addr.arpa. (46)
13:52:06.788160 IP (tos 0x0, ttl 105, id 2135, offset 0, flags [none], proto UDP (17), length 130)
    8.8.8.8.domain > 192.168.2.1.44071: [udp sum ok] 38416 NXDomain q: PTR? 164.177.237.124.in-addr.arpa. 0/1/0 ns: 237.124.in-addr.arpa. SOA dns1.hbtele.com. root.dns1.hbtele.com. 2007011605 10800 3600 604800 3600 (102)

   """
    print(linux_route_cmd) 

def print_rsyslog_conf_cmd():
    print("rsyslog_conf usage command:")
    rsyslog_conf_cmd = """

############################################################## overview ########################################################################

#### MODULES ####
#### GLOBAL DIRECTIVES ####
#### RULES ####
### begin forwarding rule ###


############################################################## overview ########################################################################

# grep -v '#' rsyslog.conf  | grep -v ^$
$WorkDirectory /var/lib/rsyslog
$ActionFileDefaultTemplate RSYSLOG_TraditionalFileFormat
$IncludeConfig /etc/rsyslog.d/*.conf
$OmitLocalLogging on
$IMJournalStateFile imjournal.state
*.info;mail.none;authpriv.none;cron.none                /var/log/messages
authpriv.*                                              /var/log/secure
mail.*                                                  -/var/log/maillog
cron.*                                                  /var/log/cron
*.emerg                                                 :omusrmsg:*
uucp,news.crit                                          /var/log/spooler
local7.*                                                /var/log/boot.log

############################################################# 配置语法基础 #######################################################################

语法格式：设施.优先级 目标（目标可以是文件、用户、远程服务器等）
设施 (facility)：日志的来源分类（如 kern 内核、authpriv 认证、mail 邮件、cron 定时任务等）
优先级 (priority)：日志的重要程度（从低到高：debug < info < notice < warn < err < crit < alert < emerg），可以通过man syslog进行查看
       Kernel constant   Level value   Meaning
       KERN_EMERG             0        System is unusable
       KERN_ALERT             1        Action must be taken immediately
       KERN_CRIT              2        Critical conditions
       KERN_ERR               3        Error conditions
       KERN_WARNING           4        Warning conditions
       KERN_NOTICE            5        Normal but significant condition
       KERN_INFO              6        Informational
       KERN_DEBUG             7        Debug-level messages
特殊符号：
    *：匹配所有（如 *.info 表示所有设施的 info 及以上级别；authpriv.* 表示 authpriv 设施的所有级别）
    none：排除该设施的所有日志（如 mail.none 表示排除邮件相关所有日志）
    -：文件路径前加 - 表示异步写入（提升性能，减少磁盘 IO 阻塞）
    :omusrmsg:*：表示广播给所有登录的终端用户

############################################################# 逐行解读配置 #######################################################################

1. *.info;mail.none;authpriv.none;cron.none /var/log/messages
收集所有设施的 info 及以上级别日志，但排除 mail（邮件）、authpriv（认证授权）、cron（定时任务）相关的所有日志，最终写入 /var/log/messages 文件。

2. authpriv.* /var/log/secure
收集 authpriv（认证 / 授权）设施的所有级别日志，写入 /var/log/secure 文件。

3. mail.* -/var/log/maillog
收集 mail（邮件）设施的所有级别日志，异步写入 /var/log/maillog 文件。

4. cron.* /var/log/cron
收集 cron（定时任务）设施的所有级别日志，写入 /var/log/cron 文件。

5. *.emerg :omusrmsg:*
收集所有设施的 emerg（紧急）级别日志，广播给所有当前登录的终端用户。
*.emerg：所有日志来源的最高级别日志（系统级紧急错误，比如内核崩溃、磁盘满到无法写入等）
:omusrmsg:*：omusrmsg 是 rsyslog 的 “用户消息输出模块”，* 表示所有登录用户（比如通过 ssh 登录的终端、本地 tty 终端）

6. uucp,news.crit /var/log/spooler
收集 uucp 设施的所有级别日志 + news 设施的 crit（严重）及以上级别日志，写入 /var/log/spooler 文件。
uucp：早期的 Unix 间文件传输服务（现在几乎不用，但配置保留兼容）

7. local7.* /var/log/boot.log
收集 local7（本地自定义设施 7）的所有级别日志，写入 /var/log/boot.log 文件。
local0-local7：rsyslog 预留的 8 个本地自定义设施，供用户 / 应用自定义日志分类
local7.*：系统启动相关的服务（如 init、systemd 启动脚本）默认会把启动日志输出到 local7 设施

############################################################ 设施 (facility) ####################################################################

facility = 日志的「来源分类」
可以把它理解为：
    内核日志
    安全认证日志
    邮件日志
    定时任务日志
    自定义应用日志
这些是 Linux 系统固定、预定义的设施：

facility 名称	代号		来源/作用
kern	         0	    内核产生的日志（硬件、驱动、内存、网络等）
user	         1	    用户进程产生的日志
mail	         2	    邮件系统（postfix、sendmail）
daemon	         3	    各种系统服务（nginx、ssh、docker 等）
auth	         4	    认证日志（登录、su、密码）
syslog	         5	    rsyslog 自身产生的日志
lpr	         6	    打印服务
news	         7	    新闻组服务（几乎不用）
uucp	         8	    uucp 旧协议（几乎不用）
authpriv        10	    安全/授权日志（更私密，存 /var/log/secure）
ftp	        11	    FTP 服务
cron	        15	    定时任务 crond
local0 ~ local7	16~23      留给用户/应用自定义使用

########################################################### others config ######################################################################

1. $WorkDirectory /var/lib/rsyslog
定义 rsyslog 服务的「工作目录」为 /var/lib/rsyslog。
作用：rsyslog 运行时需要存放临时文件、队列文件、状态文件（比如后面的 imjournal.state），这个目录就是默认的存储位置。
运维注意：如果 /var 磁盘满了，rsyslog 会无法写入状态文件，表现为 rsyslogd 进程卡死，需及时清理该目录下的临时文件。

2. $ActionFileDefaultTemplate RSYSLOG_TraditionalFileFormat
设置「日志文件默认模板」为 RSYSLOG_TraditionalFileFormat（传统文件格式）。
传统格式示例：
    Mar 17 10:01:01 ct7_node02 systemd: Started Session 2 of user root.
作用：统一所有日志文件的输出格式，避免不同日志文件格式混乱，方便用 grep/awk 等工具分析日志。

3. $IncludeConfig /etc/rsyslog.d/*.conf
引入 /etc/rsyslog.d/ 目录下所有 .conf 后缀的配置文件。

4. $OmitLocalLogging on
关闭「本地日志重复记录」。
系统中 journald（systemd 日志）和 rsyslog 会联动，默认情况下，rsyslog 会从两个渠道收集本地日志：
    /dev/log 套接字（传统方式）
    imjournal 模块（读取 journald 日志）
如果不关闭，会导致同一条日志被记录两次（重复日志）。
作用：禁止 rsyslog 从 /dev/log 读取本地日志，只通过 imjournal 模块读取 journald 的日志，避免重复。
运维注意：如果你的系统没有启用 journald（比如非 systemd 系统），开启这个参数会导致本地日志收不到，需改为 off。

5. $IMJournalStateFile imjournal.state
指定 imjournal 模块的「状态文件」名为 imjournal.state（存储路径是前面的 $WorkDirectory，即 /var/lib/rsyslog/imjournal.state）。
imjournal 模块：rsyslog 用来读取 journald 日志的核心模块（替代旧的 imuxsock）。

############################################################## overview ########################################################################

aa --show journald
aa --show rsyslog
aa --show logger
aa --show audit
aa --show dmesg

# 将日志发送到指定服务器中
aa --show rsyslog_server
# 将日志发送到数据库中
aa --show rsyslog_mysql
# 将日志通过web呈现
aa --show rsyslog_web

############################################################### others #########################################################################

默认情况下，日志文件不会显示日志的级别，通过以下方式进行修改，日志会文件会显示日志的级别

# 1. 定义自定义格式（明确包含级别）
$template MyLogFormat,"%timegenerated:::date-rfc3339% %HOSTNAME% %syslogtag% [%syslogseverity-text%] %msg%\\n"

# 2. 给每个日志文件明确指定使用自定义格式（关键：用 ;MyLogFormat 绑定格式）
*.info;mail.none;authpriv.none;cron.none                /var/log/messages;MyLogFormat
authpriv.*                                              /var/log/secure;MyLogFormat
mail.*                                                  -/var/log/maillog;MyLogFormat
cron.*                                                  /var/log/cron;MyLogFormat
*.emerg                                                 :omusrmsg:*
uucp,news.crit                                          /var/log/spooler;MyLogFormat
local7.*                                                /var/log/boot.log;MyLogFormat


systemctl restart rsyslog
logger -p user.warning "这是一条警告级别测试日志"
输出示例：
2026-03-23T16:38:42.665614+08:00 ct7_node02 systemd: [info] Started System Logging Service.
2026-03-23T16:38:45.347587+08:00 ct7_node02 root: [err] 测试认证错误日志


   """
    print(rsyslog_conf_cmd) 


def print_rsyslogd_cmd():
    print("rsyslogd usage command:")
    rsyslogd_cmd = """

############################################################## overview ########################################################################
什么是系统日志 （messages，secure）
	
为什么需要系统日志

[root@ct7_node02 ~]# rpm -qa | grep syslog
rsyslog-8.24.0-57.el7_9.3.x86_64
[root@ct7_node02 ~]# 

[root@ct7_node02 ~]# rpm -ql rsyslog
/etc/logrotate.d/syslog
/etc/pki/rsyslog
/etc/rsyslog.conf
/etc/rsyslog.d
/etc/sysconfig/rsyslog
/usr/bin/rsyslog-recover-qi.pl
/usr/lib/systemd/system/rsyslog.service
/usr/lib64/rsyslog
/usr/lib64/rsyslog/imdiag.so
/usr/lib64/rsyslog/imfile.so
...
/usr/sbin/rsyslogd
...
/usr/share/doc/rsyslog-8.24.0
/usr/share/doc/rsyslog-8.24.0/AUTHORS
/usr/share/doc/rsyslog-8.24.0/COPYING
/usr/share/doc/rsyslog-8.24.0/COPYING.ASL20
/usr/share/doc/rsyslog-8.24.0/COPYING.LESSER
/usr/share/doc/rsyslog-8.24.0/ChangeLog
/usr/share/man/man5/rsyslog.conf.5.gz
/usr/share/man/man8/rsyslogd.8.gz
/var/lib/rsyslog


AUTHORS： so many contributions
site： http://git.adiscon.com/?p=rsyslog.git;a=summary
COPYING： 


############################################################## overview ########################################################################
rsyslogd
[root@ct7_node02 ~]# man rsyslogd
(reverse-i-search)`s': cat /var/lib/rsyslog/imjournal.^Cate 
[root@ct7_node02 ~]# systemctl status rsyslog
● rsyslog.service - System Logging Service
   Loaded: loaded (/usr/lib/systemd/system/rsyslog.service; enabled; vendor preset: enabled)
   Active: active (running) since Fri 2026-03-13 09:52:36 CST; 55min ago
     Docs: man:rsyslogd(8)
           http://www.rsyslog.com/doc/
 Main PID: 1210 (rsyslogd)
   CGroup: /system.slice/rsyslog.service
           └─1210 /usr/sbin/rsyslogd -n

Mar 13 09:52:36 ct7_node02 systemd[1]: Starting System Logging Service...
Mar 13 09:52:36 ct7_node02 rsyslogd[1210]:  [origin software="rsyslogd" swVersion="8.24.0-57.el7_9.3" x-pid="1210" x-info="http://www.rsyslog.com"] start
Mar 13 09:52:36 ct7_node02 systemd[1]: Started System Logging Service.
[root@ct7_node02 ~]# 


SYNOPSIS
       rsyslogd [ -d ] [ -D ] [ -f config file ] [ -i pid file ] [ -n ] [ -N level ] [ -C ] [ -v ]



############################################################## overview ########################################################################
/etc/rsyslog.conf

############################################################## overview ########################################################################
/etc/logrotate.d/syslog

############################################################## overview ########################################################################

   """
   
def print_rsyslog_server_cmd():
    rsyslog_server_cmd = """

rsyslog 可通过 UDP/TCP 转发将日志发送到远程服务器，需要服务端和客户端都进行配置，下面是完整可直接部署的配置方案。

############################################################### server #########################################################################

1. 启用监听端口
   编辑 /etc/rsyslog.conf 或 /etc/rsyslog.d/server.conf：
   
   # 启用 TCP 监听（推荐）
   module(load="imtcp")
   input(type="imtcp" port="514")
   
   # 启用 UDP 监听（可选）
   module(load="imudp")
   input(type="imudp" port="514")

2. 按客户端分类存储（推荐）
   # 定义模板：按客户端IP/主机名分目录
   $template RemoteLogs,"/var/log/remote/%FROMHOST-IP%/%PROGRAMNAME%.log"
   # 应用模板到所有远程日志
   *.* ?RemoteLogs

3. 目录权限与重启
   mkdir -p /var/log/remote
   chown -R syslog:syslog /var/log/remote  # Debian/Ubuntu
   # chown -R root:root /var/log/remote    # RHEL/CentOS
   systemctl restart rsyslog

############################################################## customer ########################################################################

1. 最简配置（推荐）
   # 转发所有日志到远程（UDP，单@）
   *.* @192.168.1.100:514
   
   # 转发所有日志到远程（TCP，双@，生产推荐）
   *.* @@192.168.1.100:514
   
   # 仅转发 authpriv 日志到 TCP 服务器
   authpriv.* @@log-central:514

2. 现代模块化写法（omfwd，推荐）
   # 所有日志通过 TCP 转发
   action(
     type="omfwd"
     target="192.168.1.100"
     port="514"
     protocol="tcp"
     queue.filename="fwdqueue"
     action.resumeRetryCount="-1"
   )

3. 生效与验证
   # 重启服务
   systemctl restart rsyslog
   
   # 测试发送日志
   logger "Test remote log from $(hostname)"
   
   # 在服务端查看
   tail -f /var/log/remote/客户端主机名/messages

############################################################### others #########################################################################

aa --show journald
aa --show rsyslog
aa --show logger
aa --show audit
aa --show dmesg

# 将日志发送到指定服务器中
aa --show rsyslog_server
# 将日志发送到数据库中
aa --show rsyslog_mysql
# 将日志通过web呈现
aa --show rsyslog_web
   """
    print(rsyslog_server_cmd) 

def print_rsyslog_mysql_cmd():
    rsyslog_mysql_cmd = """

rsyslog 可通过 ommysql 模块写入 MySQL 数据库，下面是完整可直接部署的配置方案。

############################################################### 安装依赖 #########################################################################

# CentOS/RHEL
yum install -y rsyslog-mysql
yum install mariadb-server
yum install mariadb

# 创建数据库用户，并始化数据库
mysql_secure_installation 

############################################################## 准备数据库 ########################################################################

-- 创建数据库
CREATE DATABASE Syslog;

-- 创建专用用户
CREATE USER 'rsyslog'@'localhost' IDENTIFIED BY 'YourStrongPass';

-- 授权
GRANT ALL PRIVILEGES ON Syslog.* TO 'rsyslog'@'localhost';
FLUSH PRIVILEGES;

-- 导入默认表结构（文件来源于软件包rsyslog-mysql，是写好的 sql 语句）
mysql -u root -p < /usr/share/doc/rsyslog-8.24.0/mysql-createDB.sql

####################################################### rsyslog 配置（写入 MySQL） ###############################################################

vim /etc/rsyslog.d/mysql.conf 

# 加载 MySQL 输出模块
module(load="ommysql")

# 写入所有日志到 MySQL
*.* action(
  type="ommysql"
  server="localhost"
  db="Syslog"
  uid="rsyslog"
  pwd="YourStrongPass"
  queue.filename="dbqueue"
  action.resumeRetryCount="-1"
)
############################################################## 生效与验证 ########################################################################

# 重启服务
systemctl restart rsyslog

# 测试发送日志
logger "Test remote log from $(hostname)"

# 在数据库中查看，日志是否写入数据库
MariaDB [(none)]> use Syslog;
MariaDB [Syslog]> select * from SystemEvents; 

############################################################### others #########################################################################

aa --show journald
aa --show rsyslog
aa --show logger
aa --show audit
aa --show dmesg

# 将日志发送到指定服务器中
aa --show rsyslog_server
# 将日志发送到数据库中
aa --show rsyslog_mysql
# 将日志通过web呈现
aa --show rsyslog_web

   """
    print(rsyslog_mysql_cmd) 

def print_rsyslog_web_cmd():
    rsyslog_web_cmd = """

############################################################## overview ########################################################################

日志web可视化，以下是一些常见的方法：

1. LogAnalyzer（首选，最匹配 rsyslog+MySQL）
rsyslog+MySQL 日志展示的开源软件是 LogAnalyzer（Adiscon 出品），它原生支持 MySQL 数据源，开箱即用、配置简单。
优势：
    原生支持 rsyslog 写入 MySQL 的表结构（SystemEvents），无需改表
    支持多源：MySQL、文件、syslog 协议
    功能：过滤、搜索、排序、导出、图表、权限
    部署简单：PHP+MySQL，无需复杂依赖
官网：https://loganalyzer.adiscon.com/
适用场景：小型 / 中型日志中心，快速展示 rsyslog 入库日志

2. Graylog（企业级，功能最强，适合大规模）
3. ELK Stack（Elasticsearch + Logstash + Kibana，适合大数据）
4. Grafana + Loki（轻量可视化）

########################################################## LogAnalyzer 快速部署 #################################################################

1. 环境准备（LAMP）
yum install -y httpd php php-mysqlnd php-gd php-xml mariadb-server php-mysqlnd php-mysqli
systemctl enable --now httpd mariadb
systemctl start --now httpd mariadb
# 配置数据库
aa --show rsyslog_mysql
mysql_secure_installation

# 临时关闭 SELinux（测试用，重启后失效）
setenforce 0

# 或者永久允许 Apache 写入 config.php
semanage fcontext -a -t httpd_sys_rw_content_t "/var/www/html/loganalyzer/config.php"
restorecon -v /var/www/html/loganalyzer/config.php


2. 下载安装 LogAnalyzer
# 下载（最新版可去官网查）
wget https://download.adiscon.com/loganalyzer/loganalyzer-4.1.13.tar.gz
tar zxf loganalyzer-4.1.13.tar.gz

# 部署到 Web 目录
mkdir -p /var/www/html/loganalyzer
cp -r loganalyzer-4.1.13/src/* /var/www/html/loganalyzer/

# 权限设置（关键）
touch /var/www/html/loganalyzer/config.php
chmod 666 /var/www/html/loganalyzer/config.php
chown -R apache:apache /var/www/html/loganalyzer  # CentOS


3. Web 安装向导
访问：http://服务器IP/loganalyzer
按向导步骤
填写 MySQL 连接信息：
验证

注意：web界面填写信息的时候要和数据库保持一致尤其是 Syslog SystemEvents 要大写，若是配置失败，删除配置文件 config.php 重启服务后继续配置

############################################################### others #########################################################################

# 上述的操作通过docker的方式运行
aa --show docker_LogAnalyzer
   """
    print(rsyslog_web_cmd) 

def print_neutron_cmd():
    print("neutron usage command:")
    neutron_cmd = """
# 查看eip的属性信息
neutron floatingip-show EIP_ID
   """
    print(neutron_cmd)  

def print_login_cmd():
    print("login usage command:")
    login_cmd = """
# 快速进行登录方法
source set_env < <(echo  ;echo 1; echo FusionSphere123);TMOUT=0
   """
    print(login_cmd)  

def print_zip_cmd():
    print("zip usage command:")
    zip_cmd = """
ovs -s
   """
    print(zip_cmd)  

def print_ovs_cmd():
    ovs_cmd = """

##################################################### ovs-vsctl（核心配置：网桥、端口、控制器） #####################################################
1. 查看信息
ovs-vsctl show                # 查看所有网桥、端口、控制器完整信息
ovs-vsctl list-br             # 仅列出所有网桥名称
ovs-vsctl list-ports br0      # 列出br0上所有端口
ovs-vsctl list controller      # 查看所有控制器

2. 网桥管理
ovs-vsctl add-br br0          # 创建网桥 br0
ovs-vsctl del-br br0          # 删除网桥 br0
ovs-vsctl --may-exist add-br br0  # 存在则不报错（安全创建）

3. 端口管理（物理 / 虚拟 / 隧道）
# 添加物理端口
ovs-vsctl add-port br0 eth1    # 把 eth1 加入 br0
# 添加内部端口（如虚拟机端口、k8s ovs端口）
ovs-vsctl add-port br0 vnet0 -- set interface vnet0 type=internal
# 添加 VXLAN/GRE 隧道端口
ovs-vsctl add-port br0 vxlan0 -- set interface vxlan0 type=vxlan options:remote_ip=192.168.1.100 options:key=100
ovs-vsctl add-port br0 gre0 -- set interface gre0 type=gre options:remote_ip=192.168.1.100
# 删除端口
ovs-vsctl del-port br0 eth1    # 从 br0 删除 eth1


4. 控制器 & OpenFlow 版本
# 设置控制器（tcp:IP:6633）
ovs-vsctl set-controller br0 tcp:192.168.1.10:6633
# 删除控制器
ovs-vsctl del-controller br0

# 指定 OpenFlow 版本（常用 1.3）
ovs-vsctl set bridge br0 protocols=OpenFlow13
# 清除协议限制（自动协商）
ovs-vsctl clear bridge br0 protocols


5. VLAN / Trunk / Access
# 端口设为 Access（VLAN 10）
ovs-vsctl set port eth1 tag=10

# 端口设为 Trunk（允许 VLAN 10,20,30）
ovs-vsctl set port eth1 trunks=10,20,30

# 端口设为 Trunk 允许所有 VLAN
ovs-vsctl set port eth1 trunks=[]

6. 高级：STP/RSTP/ 组播
ovs-vsctl set Bridge br0 stp_enable=true       # 开启 STP{insert\_element\_0\_}
ovs-vsctl set Bridge br0 rstp_enable=true      # 开启 RSTP{insert\_element\_1\_}
ovs-vsctl set Bridge br0 mcast_snooping_enable=true  # 组播侦听{insert\_element\_2\_}

################################################# ovs-ofctl（流表管理：增删改查、匹配、动作） ########################################################

常用参数：
	-O OpenFlow13：指定协议版本（推荐）
	dump-flows：查看流表
	add-flow/mod-flows/del-flows：增 / 改 / 删流

1. 查看
ovs-ofctl show br0                # 查看 br0 端口、table 信息
ovs-ofctl dump-flows br0          # 查看所有流
ovs-ofctl -O OpenFlow13 dump-flows br0  # 指定 OF13 查看
ovs-ofctl dump-tables br0         # 查看表统计{insert\_element\_3\_}

2. 常用流规则示例
# 1. 允许 ICMP（ping）走普通 L2 转发
ovs-ofctl add-flow br0 "icmp,actions=NORMAL"

# 2. 从端口1进 → 从端口2出
ovs-ofctl add-flow br0 "in_port=1,actions=output:2"

# 3. 丢弃所有 ARP
ovs-ofctl add-flow br0 "arp,actions=drop"

# 4. 匹配目标IP → 转发
ovs-ofctl add-flow br0 "ip,nw_dst=192.168.1.100,actions=output:3"

# 5. VLAN 10 → 转发到端口4
ovs-ofctl add-flow br0 "dl_vlan=10,actions=output:4"

# 6. 优先级（priority=高优先）
ovs-ofctl add-flow br0 "priority=100,icmp,actions=normal"
ovs-ofctl add-flow br0 "priority=10,ip,actions=drop"


3. 删除流
ovs-ofctl del-flows br0                     # 清空所有流{insert\_element\_4\_}
ovs-ofctl del-flows br0 "icmp"              # 仅删除 icmp 流
ovs-ofctl -O OpenFlow13 del-flows br0

###################################################### ovs-appctl（运行时状态、调试、日志） ########################################################

# 查看 vswitchd 状态
ovs-appctl -t ovs-vswitchd status

# 查看网桥/端口统计
ovs-appctl -t ovs-vswitchd bridge/show br0
ovs-appctl -t ovs-vswitchd interface/show eth1

# 查看 OVS 日志级别
ovs-appctl vlog/list

# 设置日志级别（临时）
ovs-appctl vlog/set vswitchd:file:dbg

#################################################### ovs-dpctl（数据路径 dp 层：内核态） ###########################################################

ovs-dpctl show                # 查看 datapath
ovs-dpctl show-system-all     # 查看所有 dp 及端口
ovs-dpctl dump-flows          # 查看内核态已加速流（datapath 流）

########################################################### 常用组合场景速查 #####################################################################

创建网桥 + 加端口 + 控制器
ovs-vsctl add-br br0
ovs-vsctl add-port br0 eth0
ovs-vsctl set-controller br0 tcp:192.168.1.10:6633
ovs-vsctl set bridge br0 protocols=OpenFlow13

创建内部端口（给虚拟机 / 容器用）
ovs-vsctl add-br br-int
ovs-vsctl add-port br-int vif1.0 -- set interface vif1.0 type=internal
ip link set vif1.0 up
ip addr add 192.168.1.10/24 dev vif1.0

清空 OVS 所有配置（重置）
ovs-vsctl del-br br0
ovs-vsctl del-br br-int
# ... 依次删除所有网桥
   """
    print(ovs_cmd) 

def print_haproxy_cmd():
    haproxy_cmd = """

HAProxy（High Availability Proxy）是一款非常经典的高性能负载均衡器和反向代理软件，广泛应用在互联网架构和云平台

########################################################### HAProxy 是干嘛的 #####################################################################

它主要干三件事：
	负载均衡
		把请求分发到多台后端服务器
		防止单点压力过大
	反向代理
		客户端只访问 HAProxy
		后端真实服务被隐藏
	高可用
		某台后端挂了自动摘除（健康检查）

########################################################## HAProxy vs Nginx ####################################################################
|   对比项   | HAProxy | Nginx
| ---------- | ------- | -----
| 四层能力   | 强      | 一般
| 七层能力   | 强      | 强
| 负载均衡   | 专业级  | 可用
| 配置复杂度 | 偏运维  | 偏开发
| 数据库代理 | 👍      | 一般

做基础设施 → HAProxy更专业
做Web服务 → Nginx更灵活

############################################################## instance ########################################################################

# 前提：web已配置好
HAProxy节点：192.168.2.1
Web1：192.168.2.2:80
Web2：192.168.2.3:80
对外提供服务端口：80

		  localhost:80
                       |
                 +------------+
                 |  HAProxy   |
                 +------------+
                       |
          ------------------------------
          |                            |
       node-2(web1)  		  node-3(web2)
       192.168.2.2   		  192.168.2.3

[root@ct7_node01 haproxy]# yum install haproxy -y
[root@ct7_node01 haproxy]# cat haproxy.cfg
global					# 表示全局配置段
    log /dev/log local0			# 把日志发送给 syslog（通常是 rsyslog）
    log /dev/log local1 notice		# 这是 syslog 的 facility（分类标签），local0：一般用于普通访问日志，local1 notice：只记录 notice 级别及以上日志
    daemon				# 让 HAProxy 以守护进程（后台进程）运行，等价于：haproxy -D
    maxconn 4096			# 整个 HAProxy 进程允许的最大并发连接数（同时最多处理 4096 个连接，超过的连接 → 排队 / 拒绝）

defaults				# 默认参数模板”——所有 frontend / backend / listen，如果没有显式覆盖，就会继承这里的配置。
    mode http				# 表示：HAProxy工作在七层（HTTP层），四层代理写tcp （长用于 MySQL / Redis / SSH）
    log global                      # 继承 global 段的日志配置
    option httplog                  # 使用 HTTP 专用日志格式
    option dontlognull              # 不记录“空连接”日志
    timeout connect 5s              # 连接后端服务器的超时时间
    timeout client  30s             # 客户端连接最大空闲时间
    timeout server  30s             # 后端响应超时时间
    retries 3                       # 连接失败时重试次数

frontend http_front			# 前端配置：接收用户请求
    bind *:80				# 绑定当前机器的所有ip地址的80断开
    default_backend web_backend         # 默认使用的 backend 是下面的 web_backend

backend web_backend			# 后端配置：负载均衡到两个web节点
    balance roundrobin			# 轮询（最常用），leastconn（连接数最少优先，更适合长连接）

    option httpchk GET /		# HAProxy会定期请求 /，如果返回不是 200，会自动摘除该节点

    server web1 192.168.2.2:80 check	# 增强写法（server web1 192.168.2.2:80 check inter 2000 fall 3 rise 2），inter 2000：每2秒检测一次，fall 3：连续3次失败才认为down，rise 2：恢复2次才认为up
    server web2 192.168.2.3:80 check

[root@ct7_node01 haproxy]# systemctl start haproxy
[root@ct7_node01 haproxy]# systemctl enable haproxy

# 在ct7_node01上访问curl localhost发现会来回切换web，若关掉web1，会自动剔除web1

############################################################## caution #########################################################################

1、 haproxy 默认没有日志需要单独配置
	vim /etc/rsyslog.d/haproxy.conf
	local0.*    /var/log/haproxy-access.log
	local1.*    /var/log/haproxy-error.log
	
	touch /var/log/haproxy-access.log
	touch /var/log/haproxy-error.log
	chmod 644 /var/log/haproxy-*.log

	systemctl restart rsyslog
	systemctl restart haproxy
	aa --show rsyslog_conf

2、 如果需要会话保持，修改后端配置
backend web_backend
    balance roundrobin
    cookie SERVERID insert indirect nocache

    server web1 192.168.2.2:80 check cookie web1
    server web2 192.168.2.3:80 check cookie web2
	
3、 支持真实IP（生产必备），后端就能拿到X-Forwarded-For即，真正访问web的ip（非haproxy ip）
frontend http_front
    bind *:80
    option forwardfor
	
4、 目前haproxy是单点，正确的HA应该：HAProxy + Keepalived（VIP漂移）
   aa --show keepalived

   """
    print(haproxy_cmd) 

def print_docker_repo_cmd():
    docker_repo_cmd = """
# 配置文件路径
[root@ct7_node01 ~]# cat /etc/docker/daemon.json
{
  "registry-mirrors": [
    "https://docker.1ms.run",
    "https://docker.chenby.cn"
  ]
}

# 查看仓库是否生效
[root@ct7_node01 ~]# docker info
...
 Registry Mirrors:
  https://docker.1ms.run/
  https://docker.chenby.cn/
 Live Restore Enabled: false
...
   """
    print(docker_repo_cmd) 

def print_docker_theory_cmd():
    docker_theory_cmd = """

################################################################ what ##########################################################################

Docker 的关键组成：
| 组成                  | 本质/作用                   | 核心技术
| --------------------- | --------------------------- | --------------------------------------
| **镜像（Image）**     | 应用和依赖的静态打包        | **UnionFS（如 overlay2）**：层叠文件系统
| **容器（Container）** | 镜像的运行实例              | **Namespace + cgroup**：隔离进程、网络、文件系统、资源
| **Docker Daemon**     | 管理镜像、容器和网络        | 后台服务，负责调用内核能力
| **Docker CLI**        | 与 Docker Daemon 交互的接口 | 命令行操作，发起 API 请求

Docker 并不是自己实现虚拟化，它依赖 Linux 内核的几大机制：
1、命名空间（Namespace） —— 隔离
  PID、Mount、Network、UTS、IPC、User、Cgroup 等
  每个容器看起来像独立的系统
2、控制组（cgroup） —— 资源管理
  CPU、内存、IO、网络带宽等限制
  避免容器“吃掉”宿主机资源
3、联合文件系统（UnionFS） —— 高效存储
  overlayfs, aufs
  镜像分层，节省空间，启动速度快
4、容器化进程
  Docker 容器本质上是 在宿主机上隔离的普通进程
  容器 PID=1 的进程就是容器的“主进程”，它启动时会触发 namespace 隔离

############################################################# 启动顺序图（简化版） #########################################################################
：
Docker CLI
    │
    ▼
Docker Daemon
    │
    ├─ 检查/拉取镜像
    ├─ 合并镜像层 → overlayfs
    ├─ 准备 rootfs
    ├─ 配置 namespace & cgroup
    │
    ▼
runc / container runtime
    │
    ├─ clone() → 创建 namespace
    ├─ pivot_root → 切换 rootfs
    ├─ mount /proc, /sys
    ├─ 配置网络
    └─ exec 容器主进程 (/bin/bash)

########################################################### runc 与 Docker 的关系 #################################################################

Docker CLI
    │
    ▼
Docker Daemon
    │
    └── 调用 runc
         ├─ 设置 namespace / cgroup
         ├─ 挂载 rootfs
         ├─ 配置网络（veth）
         └─ exec 容器主进程
		 
############################################################ 除了 runc，还有 ########################################################################

| 运行时              | 特点
| ------------------- | ---------------------------
| **crun**            | 更轻量，C 语言实现，启动更快，适合大量短生命周期容器
| **containerd-shim** | Docker 内部使用，管理进程生命周期和 stdio
| **gVisor**          | 用户态内核，安全隔离更强，牺牲性能
| **Kata Containers** | VM+容器混合，增强隔离

   """
    print(docker_theory_cmd) 

def print_dockerdir_cmd():
    dockerdir_cmd = """
/var/lib/docker/ 是 Docker 的核心数据根目录，Docker 所有镜像、容器、卷、网络、日志、缓存全都存在这里
############################################################## overview ########################################################################
[root@ct7_node02 ~]# ll /var/lib/docker/             | 作用
total 4                                              | -------------------------------------------------------------------------------------------------
drwx--x--x  4 root root  120 May 11 09:33 buildkit   | BuildKit 构建缓存目录，Docker 在构建镜像时使用 BuildKit，会把中间层缓存、build 状态等存这里。
drwx--x---  3 root root   78 May 11 16:53 containers | 存储每个容器的运行状态、日志和元数据。里面每个子目录就是一个容器的 ID。
drwx------  3 root root   22 May 11 09:33 image      | 存镜像元数据、层级关系、配置、索引，是管理目录，几乎不占大磁盘。
drwxr-x---  3 root root   19 May 11 09:33 network    | Docker 网络相关的配置文件，比如 bridge、overlay 网络的配置信息、子网、IP 分配表等。
drwx--x--- 11 root root 4096 May 22 09:07 overlay2   | 存镜像层真实文件、容器读写层，是数据目录，磁盘占用最大。
drwx------  4 root root   32 May 11 09:33 plugins    | Docker 插件目录，比如存储 volume plugin、network plugin 等插件信息。
drwx------  2 root root    6 May 22 09:07 runtimes   | Docker 容器运行时目录，存放 runc 或其他容器运行时的相关文件。
drwx------  2 root root    6 May 11 09:33 swarm      | 如果 Docker 作为 swarm manager 使用，这里存储 swarm 集群相关的状态信息，包括服务、节点、任务信息。
drwx------  2 root root    6 May 22 09:07 tmp        | 临时目录，用于存放 Docker 临时文件。
drwx------  2 root root    6 May 11 09:33 trust      | Docker Content Trust 的相关信息，签名和信任策略存储目录。
drwx-----x  2 root root   50 May 22 09:07 volumes    | Docker volume 的数据存储目录，每个 volume 都会对应一个子目录，里面存储具体 volume 的数据。

# /var/lib/docker/ 下的这些目录都不是通过 RPM 包直接安装的文件，它们是 Docker 在运行过程中动态创建的，属于 Docker 的“运行数据目录”，而不是某个 rpm 包自带的静态文件。

############################################################## buildkit ########################################################################
############################################################# containers #######################################################################
是 Docker 在宿主机上为某个容器保存的“运行时元数据目录”。
[root@ct7_node02 ~]# tree /var/lib/docker/containers/
/var/lib/docker/containers/
└── 1cf27835ba7562b7d6a8e5dca48c3bcba31d89d354a6ec8c2f82033fc2996a61     # 每个子目录就是一个容器的 ID ，当前系统只有一个容器，所以就这一个目录
    ├── 1cf27835ba7562b7d6a8e5dca48c3bcba31d89d354a6ec8c2f82033fc2996a61-json.log     # 容器内的服务产生的日志
    ├── checkpoints         # 用于容器冻结/迁移，会保存进程状态、内存、namespace等等
    ├── config.v2.json      # 容器自身配置（核心元数据），记录容器 ID、镜像、环境变量、网络 namespace、挂载点等等
    ├── hostconfig.json     # 描述容器如何运行在宿主机上，包含cgroup 配置、namespace 配置、端口映射、restart policy等等
    ├── hostname            # 容器 hostname
    ├── hosts               # 容器自己的 /etc/hosts，Docker 自动生成
    ├── mounts              # 目录，运行时 mount 数据（volume、tmpfs、bind mount...）
    ├── resolv.conf         # 容器 DNS 配置
    └── resolv.conf.hash    # resolv.conf 的 hash 校验值

3 directories, 7 files
[root@ct7_node02 ~]# docker ps -a
CONTAINER ID   IMAGE     COMMAND              CREATED       STATUS                  PORTS     NAMES
1cf27835ba75   httpd     "httpd-foreground"   2 weeks ago   Exited (0) 5 days ago             my-httpd
[root@ct7_node02 ~]#

############################################################### image ##########################################################################
Docker 镜像存储目录，里面有不同存储驱动的具体实现（比如 overlay2 的元数据），以及 image 的元数据（manifest、layer info）。
[root@ct7_node02 ~]# tree /var/lib/docker/image
/var/lib/docker/image		# Docker 统一存放所有存储驱动镜像元数据的地方
└── overlay2				# 当前使用的是 overlay2 存储驱动（Linux 标准、默认、最高效）
    ├── distribution		# 存放远程仓库相关元数据，镜像从哪个 registry 拉取、认证信息、manifest 信息
    ├── imagedb             # 镜像的元数据（image metadata），即每个镜像的“身份证”，包括它的 sha256 校验值、创建时间、标签、层结构等。
    │   ├── content
    │   │   └── sha256
    │   │       └── 627c383437d53d53f027b45edd5bf611313e47d619852f995fa81d966ff543cc   # 镜像的内容元信息，内容通常是 JSON 文件，记录了这个镜像的具体信息。
    │   └── metadata        # 镜像元数据（创建时间、作者、架构等）
    │       └── sha256
    ├── layerdb         # 镜像层数据库，管理每个镜像层（layer）的实际存储信息。Docker 镜像其实是由一层一层叠加起来的，每一层都有自己的 SHA256 哈希值。
    │   ├── mounts        # 记录挂载信息，每次容器启动时，Docker 会用这些信息挂载 overlayfs 来组合镜像层。
    │   │   └── 1cf27835ba7562b7d6a8e5dca48c3bcba31d89d354a6ec8c2f82033fc2996a61
    │   │       ├── init-id     # 用于管理挂载关系和层级父子关系。
    │   │       ├── mount-id    # 用于管理挂载关系和层级父子关系。
    │   │       └── parent      # 用于管理挂载关系和层级父子关系。
    │   ├── sha256        # 所有镜像层的元数据
    │   │   ├── 77a2b55fbe8b9984ce0af3ffc0b0ab62507668e63306ec161a585e587a3eb164
    │   │   │   ├── cache-id      # 层的缓存 ID，用于加速镜像复用。
    │   │   │   ├── diff          # 这一层的实际文件差异（差异文件的路径），这个目录通常存储 tarball 解压后的文件。
    │   │   │   ├── size          # 这一层的大小。
    │   │   │   └── tar-split.json.gz    # 记录了 tar 文件的拆分索引信息，Docker 用它来快速重建镜像层。
    │   │   ├── 9a07d3e82a97e3f52170400ec091d741b11cacc33187b216fd46700dbbbc4ead
    │   │   │   ├── cache-id
    │   │   │   ├── diff
    │   │   │   ├── parent        # 父层 ID，用于构建叠加关系。
    │   │   │   ├── size
    │   │   │   └── tar-split.json.gz
    ─   ─   ─
    │   │   └── fad25bac695630eaa3fb18b590efbd3bf07f432c8a6bb66dd1dd2bda182b03e2
    │   │       ├── cache-id
    │   │       ├── diff
    │   │       ├── parent
    │   │       ├── size
    │   │       └── tar-split.json.gz
    │   └── tmp             # 临时目录，用于存储在镜像创建或拉取过程中的中间数据。
    └── repositories.json        # 记录镜像名 <-> 镜像 ID 的映射关系，比如：ubuntu:22.04 对应哪个 sha256 镜像 ID，docker images 命令就是读这个文件

查看镜像信息：docker image inspect <img id>
############################################################# network ##########################################################################
############################################################# overlay2 #########################################################################
Docker 使用 OverlayFS 存储镜像层（image layer）和容器层（container layer）的地方
[root@ct7_node02 ~]# ll /var/lib/docker/overlay2/
total 0
drwx--x--- 4 root root     72 May 11 16:49 28456a2e0a852003abd4b16fc449142d14f789de793fac23d534b5c5786b27d4       # 代表一个镜像层（readonly layer）或者一个容器层（rw layer），本质上就是 OverlayFS 的一个 layer。
drwx--x--- 4 root root     72 May 11 16:49 5d1944ed32f8650227bbb31813a8f0b40a2599647b3917d77d9168c4d80b5103       #
drwx--x--- 4 root root     72 May 11 16:49 620138cef18ae43eb981431ebbd7a8c92fe09914a50810ef716bf3b0dfc5fb3b       #
drwx--x--- 4 root root     55 May 22 11:01 86e12c2956c478543f56676b01aafa3aaab4b5e09d2362485f44bc2df5e28834       #
drwx--x--- 4 root root     72 May 11 16:53 86e12c2956c478543f56676b01aafa3aaab4b5e09d2362485f44bc2df5e28834-init  # 容器初始化层
drwx--x--- 3 root root     47 May 11 16:49 877f1a33fdba17813a845c83299cdf20f0ee0c4f0c6c9fad43b5640c74bdc56e       #
drwx--x--- 4 root root     72 May 11 16:49 89756c93d920c9f925b1fbe5d5e768239d79ed1601bc37bc0341705ccf4bb8b5       #
drwx--x--- 4 root root     72 May 11 16:53 ae628d06fd0881c519cbde170a34716f42cf68f80d2dfe21a9d87a2e86b5d01e       #
brw------- 1 root root 253, 0 May 22 09:07 backingFsBlockDev                                                      #
drwx------ 2 root root    278 May 11 16:53 l    # overlay2 做的短链接优化
[root@ct7_node02 ~]# 

目录里的核心文件作用
1. diff/: 这一层对文件系统做出的修改。
2. lower: cat lower 可能看到l/AAA:l/BBB:l/CCC,意思是当前层的下面还有AAA layer,BBB layer,CCC layer OverlayFS 会把这些层叠加起来。
3. merged/: 容器最终看到的根文件系统(容器里的 /),只有运行中的容器才有,停止的容器 merged 也会消失
4. work/: 内核专用,用于copy-up、rename、whiteout、元数据同步等，用户一般不碰
5. committed: 这一层已经提交完成,通常镜像层、已稳定的 layer
6. link: 解决 Linux mount 参数长度限制

overlay2 本质： 很多只读镜像层 + 一个容器可写层 + OverlayFS 联合挂载 = 容器根文件系统

############################################################# plugins ##########################################################################
############################################################# runtimes #########################################################################
############################################################### swarm ##########################################################################
################################################################ tmp ###########################################################################
############################################################### trust ##########################################################################
############################################################## volumes #########################################################################

   """
    print(dockerdir_cmd) 

def print_qemu_img_cmd():
    qemu_img_cmd = """

############################################################## create ##########################################################################

create 创建镜像
qemu-img create -f qcow2 disk.qcow2 20G
    -f：指定镜像格式（qcow2 最常用，稀疏镜像、支持快照 / 压缩）
    特点：qcow2 是稀疏文件，初始占用空间远小于设定容量
############################################################## info ##########################################################################

info 查看镜像信息
qemu-img info disk.qcow2

############################################################## convert ##########################################################################

convert 镜像格式转换（最常用）
# 格式：qemu-img convert [-f 原格式] [-O 目标格式] 源镜像 目标镜像
# raw → qcow2
qemu-img convert -f raw -O qcow2 disk.raw disk.qcow2

# qcow2 → vmdk（VMware）
qemu-img convert -O vmdk disk.qcow2 disk.vmdk

# 转换+压缩（减小占用）
qemu-img convert -c -O qcow2 old.qcow2 new.qcow2
############################################################## resize ##########################################################################

resize 扩容 / 缩容镜像
# 1. 扩容（推荐，安全）：给镜像增加 10G
qemu-img resize disk.qcow2 +10G

# 2. 直接设置总容量为 30G
qemu-img resize disk.qcow2 30G

############################################################## snapshot ##########################################################################

snapshot 镜像快照管理
# 创建快照
qemu-img snapshot -s snap01 disk.qcow2

# 查看所有快照
qemu-img snapshot -l disk.qcow2

# 恢复到指定快照
qemu-img snapshot -a snap01 disk.qcow2

# 删除快照
qemu-img snapshot -d snap01 disk.qcow2
############################################################## check ##########################################################################

check 检查镜像损坏
qemu-img check disk.qcow2

# 自动修复简单错误（谨慎使用）
qemu-img check -r all disk.qcow2

############################################################## caution #########################################################################

1、操作镜像前先关闭虚拟机，禁止挂载/运行时转换、resize、修复。
2、qcow2 快照是内部快照，大量快照建议改用外部差分镜像。
3、resize 只改镜像层，系统内还要用 fdisk/parted/resize2fs 扩容分区。
4、跨虚拟化平台迁移（KVM ↔ VMware）优先用 convert 转对应格式。
5、 aa --show qcow2(qcow2简介)
   """
    print(qemu_img_cmd) 

def print_qcow2_cmd():
    qcow2_cmd = """

qcow2 是 QEMU/KVM 虚拟化平台主流的磁盘镜像格式，全称 QEMU Copy-On-Write version 2，是目前 Linux 虚拟化最常用的虚拟机磁盘格式。

############################################################## overview ########################################################################

一、核心特点

写时复制（Copy-On-Write）
    仅在数据被修改时才真正写入新数据，原始数据保留，天然支持快照、差分镜像。

稀疏文件，节省空间
    初始创建时不占用完整磁盘大小，只随实际写入数据动态扩容。
    例：创建 100G 镜像，初始可能仅几 MB。

原生支持快照
    可快速创建 / 恢复虚拟机快照，无需额外工具，适合测试、回滚场景。

支持压缩、加密
    镜像可压缩瘦身，也支持磁盘加密，提升安全性。

支持差分镜像（后端镜像）
    基于一个基础母盘创建多个子镜像，子盘只存差异数据，大量部署虚拟机时极致省空间。

兼容特性
    支持大磁盘、集群、元数据优化，性能接近原生裸盘，KVM 环境首选。
	
############################################################## others ##########################################################################

aa --show qemu_img

   """
    print(qcow2_cmd) 

def print_liutong_cmd():
    print("liutong usage command:")
    liutong_cmd = """

H3C交换机 接口做流统

########################################### 已知信息 ############################################################# 

客户源ip 172.16.16.202   云主机目的ip  10.166.152.19

<TJJJJA6-601-3-17_3-18-A1P1-ASW-H6900-01U47>display current-configuration interface XGE1/0/8
#
interface Ten-GigabitEthernet1/0/8
 port link-mode route
 duplex full
 ip binding vpn-instance RQXG414DLDPI7360MISQ
 ip address 10.9.196.22 255.255.255.252
 qos apply policy TenGigabitEthernet108 inbound 
 qos apply policy TenGigabitEthernet108 outbound 
 ipv6 address FD2A:7C9E:B341::3/127
#
return


########################################### 流统 ############################################################# 

 
1、进入系统视图：
system-view

2、创建ACL：
创建高级ACL（范围在3000~3999）：
acl advanced 3000（dis acl all 确保 acl 3000 未使用）

3、定义规则：
对于高级ACL，可以定义更详细的规则，例如：
rule 1 permit ip source 172.16.16.202 0
dis this


4、应用规则：
将ACL应用到接口上，例如应用到Ten-GigabitEthernet 1/0/8端口，并指定inbound或outbound：
interface Ten-GigabitEthernet 1/0/8
packet-filter 3000 inbound
display this


5、验证配置：
quit
display packet-filter interface Ten-GigabitEthernet 1/0/8 inbound （开始打流量并观察是否命中）


6、清除统计（用户视图下执行，不要在 system-view 里）
quit
reset acl counter 3000


########################################### 清除配置 ############################################################# 

1、清除接口配置
system-view
interface Ten-GigabitEthernet 1/0/8
display this
undo packet-filter 3000 inbound
display this
quit

2、 清除acl
acl advanced 3000
display this
quit
undo acl advanced 3000
dis acl all

3、保存配置
save
y
y
   """
    print(liutong_cmd) 

