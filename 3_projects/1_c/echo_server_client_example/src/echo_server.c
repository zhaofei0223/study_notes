
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <sys/socket.h>
#include <netinet/in.h>
#include <arpa/inet.h>

#define PORT 8080
#define BUF_SIZE 1024

int main(int argc, char *argv[]) {
  // 1. 创建 TCP socket
  int listen_fd = socket(AF_INET, SOCK_STREAM, 0);
  if (listen_fd == -1) {
    perror("socket failed");
    exit(EXIT_FAILURE);
  }

  // 2. 绑定地址（IP + 端口）
  struct sockaddr_in serv_addr;
  memset(&serv_addr, 0, sizeof(serv_addr));
  serv_addr.sin_family = AF_INET;
  serv_addr.sin_addr.s_addr = INADDR_ANY;   // 绑定所有本地IP
  serv_addr.sin_port = htons(PORT);         // 端口转换为网络字节序

  if (bind(listen_fd, (struct sockaddr*)&serv_addr, sizeof(serv_addr)) == -1) {
    perror("bind failed");
    close(listen_fd);
    exit(EXIT_FAILURE);
  }

  // 3. 监听连接（等待队列长度为5）
  if (listen(listen_fd, 5) == -1) {
    perror("listen failed");
    close(listen_fd);
    exit(EXIT_FAILURE);
  }
  printf("Server listening on port %d...\n", PORT);

  // 4. 接受客户端连接（循环处理单客户端，实际需并发）
  struct sockaddr_in client_addr;
  socklen_t client_len = sizeof(client_addr);
  int conn_fd = accept(listen_fd, (struct sockaddr*)&client_addr, &client_len);
  if (conn_fd == -1) {
    perror("accept failed");
    close(listen_fd);
    exit(EXIT_FAILURE);
  }

  // 打印客户端信息
  char client_ip[INET_ADDRSTRLEN];
  inet_ntop(AF_INET, &client_addr.sin_addr, client_ip, INET_ADDRSTRLEN);
  printf("Accepted connection from %s:%d\n", client_ip, ntohs(client_addr.sin_port));

  // 5. 回显数据（接收后原样返回）
  char buf[BUF_SIZE];
  ssize_t n;
  while((n = recv(conn_fd, buf, BUF_SIZE - 1, 0)) > 0) {
    buf[n] = '\0';  // 确保字符串结束
    printf("Received: %s", buf);
    send(conn_fd, buf, n, 0);   // 回显
  }

  if (n == -1) {
    perror("recv failed");
  }

  printf("Client disconnected\n");

  // 6. 关闭连接
  close(conn_fd);
  close(listen_fd);

  return 0;
}


