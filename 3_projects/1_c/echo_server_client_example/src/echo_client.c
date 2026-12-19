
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
  // 1. 创建TCP socket
  int sock_fd = socket(AF_INET, SOCK_STREAM, 0);
  if (sock_fd == -1) {
    perror("socket failed");
    exit(EXIT_FAILURE);
  }

  // 2. 连接服务器
  struct sockaddr_in serv_addr;
  memset(&serv_addr, 0, sizeof(serv_addr));
  serv_addr.sin_family = AF_INET;
  serv_addr.sin_port = htons(PORT);
  // 转换服务器IP（此处为本地回环地址）
  if (inet_pton(AF_INET, "127.0.0.1", &serv_addr.sin_addr) <= 0) {
    perror("invalid address");
    close(sock_fd);
    exit(EXIT_FAILURE);
  }

  if (connect(sock_fd, (struct sockaddr*)&serv_addr, sizeof(serv_addr)) == -1) {
    perror("connect failed");
    close(sock_fd);
    exit(EXIT_FAILURE);
  }
  printf("Connected to server\n");

  // 3. 发送数据并接收回显
  char buf[BUF_SIZE];
  while (1) {
    printf("Enter message (q to quit): ");
    fgets(buf, BUF_SIZE, stdin);  // 从键盘输入
    if (buf[0] == 'q' && (buf[1] == '\n' || buf[1] == '\0')) {
      break;
    }

    send(sock_fd, buf, strlen(buf), 0);
    ssize_t n = recv(sock_fd, buf, BUF_SIZE, 0);
    if (n <= 0) {
      perror("recv failed");
      break;
    }
    buf[n] = '\0';
    printf("Echo:%s", buf);
  }

  // 4. 关闭连接
  close(sock_fd);
  return 0;

}


