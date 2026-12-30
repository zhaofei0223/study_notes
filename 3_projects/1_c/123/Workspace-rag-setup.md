## Docker 配置
 * 在 Linux 电脑上通过 `docker info` 确认当前 docker 是否可用。
   ```bash
   docker info
   ```
   * 如果尚未安装 Docker，则需要先安装：
     https://docs.docker.com/engine/install/


   * 如果访问 `/var/run/docker.sock` 文件时出现 `permission denied`，
       ![image](https://github.sec.samsung.net/CodingAssistant/cline/assets/84316/a4942d85-a23e-4a6e-a23e-a51a9a8f87af)

   * [将 /var/run/docker.sock 文件的权限改为 666，使组内其他用户也可以访问](https://github.com/occidere/TIL/issues/116)
     * 方法 1：
     ```bash
      sudo usermod -aG docker $USER
      newgrp docker
     ```
     * 方法 2：
     ```bash 
     sudo chmod 666 /var/run/docker.sock
     ```

     * 之后，再次运行 `docker info`，确认不再出现 `permission denied`。

