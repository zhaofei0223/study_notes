### 步骤 1. UMS (User Management System)
- UMS 是为希望使用 **Cline<sup>SR</sup>** 与 **code.i<sup>SR</sup>** 的用户管理 Token 的系统。
- UMS 的主要功能是签发 Token 以确认用户身份的合法性。必须签发 Token 后才能正常使用服务。
- 以下是 UMS 中 Token 管理界面的示例。

  <img src="images/prerequsites/ums-token-1.png">

### 步骤 2. 访问 UMS 服务
1. 访问 **[UMS 网站](https://aicoding.sec.samsung.net)**。
1. 出现登录界面后，通过 ADSSO 认证进行登录。
1. 随后将显示如下界面。

    <img src="images/prerequsites/ums-token-2.png">

### 步骤 3. 同意隐私政策（Privacy Policy）
1. 如果用户尚未同意，会显示同意界面（如果已经同意过，则不会显示该界面，可直接前往步骤 5）。
1. 点击底部的"同意"（Agree）。

    <img src="images/prerequsites/ums-token-3.png">

### 步骤 4. 等待管理员批准
- 同意隐私政策后，用户会在系统内部被自动登记到 Wait List 中。
  > 如无特殊情况，同意后会自动完成批准。
- 经管理员审核并批准（Approve）后，已签发的 Token 即处于可用状态。
  > 🚨NOTE🚨 目前不支持管理员批准后的自动通知功能。
  > 是否已批准，可通过登录 UMS 后是否能进入下一步来确认。

### 步骤 5. 签发 Token
- 如果尚未签发 Token，会显示如下界面：

  <img src="images/prerequsites/ums-token-4.png">

- 点击 `Generate` 按钮即可生成新的 Token。

  <img src="images/prerequsites/ums-token-5.png">

- 复制生成的 Token 信息。
- 复制的 Token 在 IDE 中用于用户身份认证时需要。

### [NOTE] Token 管理
- Token 只能由签发它的**授权用户本人**使用，绝对**不可与他人共享**。
- Token 默认自签发之时起 1 年内有效。
- 如果 Token 泄露，或因其他原因需要使其失效，可点击 **Revoke** 按钮进行废止。
  - 废止后，将无法再使用原有 Token 进行认证。
- 废止 Token 后，**Generate** 按钮会被激活，可以重新签发新的 Token。
- 新签发的 Token 需要重新输入到 IDE 中。

<hr>
<div dir="ltr">
[[:point_left: 简介|Welcome-to-cline]]
</div>
<div dir="rtl">
[[安装 VSCode IDE :point_right:|VSCode-IDE-Installation(Eng)]]
</div>