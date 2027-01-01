下面是一份 Debian 上安装 FreeSWITCH 的指导。生产环境建议用 Debian 12（Bookworm）或 Debian 13，优先选择官方软件源；如果只是学习测试，也可以用 Docker。
一、安装前准备
1. 系统更新
sudo apt update && sudo apt upgrade -y
2. 安装基础工具
sudo apt install -y \
  build-essential git wget curl gnupg2 \
  pkg-config autoconf automake libtool \
  libncurses5-dev libssl-dev libsqlite3-dev \
  libpcre3-dev libedit-dev libjpeg-dev \
  libcurl4-openssl-dev libspeex-dev \
  libspeexdsp-dev libldns-dev \
  liblua5.2-dev libxml2-dev \
  libexpat1-dev libzstd-dev \
  libc-dev-bin
3. 建议配置
至少 2 核 CPU、4 GB 内存。
生产环境建议 8 GB 以上内存。
磁盘预留 20 GB 以上。
关闭不必要的服务，确保 UDP 5060/5080、RTP 端口范围可访问。
不要直接用 root 长期运行，建议创建普通用户并加入 sudo。
二、方式一：Debian 官方源安装
这是最简单的方式，但版本通常不是最新。
sudo apt update
sudo apt install -y freeswitch freeswitch-meta-all
如果只想安装基础核心和常用模块：
sudo apt install -y \
  freeswitch \
  freeswitch-mod-console \
  freeswitch-mod-event-socket \
  freeswitch-mod-sofia \
  freeswitch-mod-dialplan-xml \
  freeswitch-mod-commands \
  freeswitch-mod-sndfile \
  freeswitch-mod-native-file
启动服务：
sudo systemctl enable --now freeswitch
sudo systemctl status freeswitch
查看日志：
sudo journalctl -u freeswitch -f
进入 CLI：
fs_cli
退出：
/exit
三、方式二：源码编译安装
适合需要较新版本、自定义模块或二次开发的场景。
1. 下载源码
cd /usr/local/src
sudo git clone GitHub - signalwire/freeswitch: FreeSWITCH is a Software Defined Telecom Stack enabling the digital 
cd freeswitch
查看版本：
git log -1 --oneline
2. 编译前配置
./bootstrap.sh -j$(nproc)
./configure --prefix=/usr/local/freeswitch
如果依赖缺失，根据 configure 输出补装对应开发包。
3. 编译和安装
make -j$(nproc)
sudo make install
sudo make samples
4. 创建运行用户
sudo useradd -r -s /usr/sbin/nologin freeswitch
sudo chown -R freeswitch:freeswitch /usr/local/freeswitch
5. 配置 systemd 服务
新建：
sudo nano /etc/systemd/system/freeswitch.service
写入：
[Unit]
Description=FreeSWITCH
After=network.target

[Service]
Type=simple
User=freeswitch
Group=freeswitch
WorkingDirectory=/usr/local/freeswitch
ExecStart=/usr/local/freeswitch/bin/freeswitch -nf -nonat
Restart=always
RestartSec=5
LimitNOFILE=65536

[Install]
WantedBy=multi-user.target
启用并启动：
sudo systemctl daemon-reload
sudo systemctl enable --now freeswitch
sudo systemctl status freeswitch
首次测试时可以先手动运行：
sudo /usr/local/freeswitch/bin/freeswitch -nf
四、基础验证
1. 检查进程
ps aux | grep freeswitch
2. 检查 SIP 监听
sudo ss -lunp | grep 5060
sudo ss -ltnp | grep 5060
3. 进入 CLI 查看状态
fs_cli
执行：
sofia status
sofia status profile internal
show channels
show registrations
正常情况下，internal profile 应显示为运行状态。
五、配置一个测试分机
默认示例配置通常位于：
/usr/local/freeswitch/conf/directory/default.xml
Debian 安装版一般在：
/etc/freeswitch/directory/default.xml
找到类似配置：
<user id="1000">
  <params>
    <param name="password" value="1234"/>
  </params>
</user>
可以先使用 1000 分机和密码 1234 测试。
修改后重新加载：
fs_cli
reloadxml
sofia profile internal restart
软电话填写：
分机：1000
密码：1234
服务器：FreeSWITCH 的 IP
端口：5060
协议：UDP/TCP
注册成功后，可拨打默认测试号码，例如 1001、9196 等，具体取决于示例拨号计划。
六、防火墙和端口
FreeSWITCH 至少需要：
5060/udp：SIP
5060/tcp：SIP TCP
5080/udp：外部 SIP
16384-32768/udp：RTP 媒体端口
如果使用 ufw：
sudo ufw allow 5060/udp
sudo ufw allow 5060/tcp
sudo ufw allow 5080/udp
sudo ufw allow 16384:32768/udp
云服务器还要在云平台安全组中放行对应端口。
七、NAT 环境注意事项
如果 FreeSWITCH 在云服务器或 NAT 后面，需要配置公网 IP。
在 internal.xml 或 vars.xml 中检查：
<param name="external-ip" value="你的公网IP"/>
或者使用自动检测：
<param name="external-ip" value="auto"/>
如果出现“能注册但单通、听不到声音”，优先检查：
RTP 端口是否放行；
公网 IP 是否正确；
NAT 映射是否正确；
SDP 中的地址是否为可访问地址；
防火墙是否拦截 UDP。
八、常用排障命令
# 实时查看日志
sudo tail -f /var/log/freeswitch/freeswitch.log

# 查看 SIP 注册
fs_cli -x "show registrations"

# 查看当前通话
fs_cli -x "show channels"

# 查看 Sofia 状态
fs_cli -x "sofia status"

# 开启 SIP 调试
fs_cli -x "sofia global siptrace on"

# 关闭 SIP 调试
fs_cli -x "sofia global siptrace off"
也可以用 Wireshark 抓包：
sudo tcpdump -i any -nn port 5060 or port 5080
九、Docker 快速体验
如果只是学习，可使用官方或社区镜像。注意：Docker 中需要正确映射 SIP 和 RTP 端口，RTP 范围较大，生产环境更建议直接安装。
示例：
docker run -d \
  --name freeswitch \
  --net=host \
  --restart=unless-stopped \
  signalwire/freeswitch:latest
查看日志：
docker logs -f freeswitch
进入容器：
docker exec -it freeswitch bash
十、下一步建议
完成基础注册和通话后，再按顺序学习：
拨号计划 dialplan；
录音、放音、IVR；
SIP Trunk 对接；
WebRTC 与 SIP 互通；
ESL 外部控制；
呼叫队列、转接和会议；
与 ASR/TTS 或 AI Agent 对接。
如果你准备做 AI 语音外呼，建议下一步重点配置 ESL、音频流、VAD、ASR/TTS 回调和通话日志，而不是先深入运营商级 SBC 功能。