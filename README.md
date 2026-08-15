<div align=center>
  <img width=200 src="https://bot.snowy.moe/logo.png"  alt="image"/>
  <h1 align="center">MuiceBot-Plugin-Status</h1>
  <p align="center">现代化的 Muika-After-Story 状态查看插件，支持服务器状态、模型用量查询

</p>
</div>
<div align=center>
  <img src="https://img.shields.io/badge/MAS-Plugin-brown" alt="MAS Plugin">
  <img src="https://img.shields.io/badge/Code%20Style-Black-121110.svg" alt="codestyle">
  <a href='https://qm.qq.com/q/y1gC9PU4IU'><img src="https://img.shields.io/badge/QQ群-26時聊天室-purple" alt="QQ群组"></a>
</div>

<details>
    <summary>效果示例</summary>
    <img src="./src/example.png" alt="example" style="zoom: 33%;" />
</details>

## 使用方式

使用 `.status` 或 `/status` 即可

## 配置项

### status__avatar_url

- 说明: bot 头像链接

- 类型: str

- 默认值: https://s2.loli.net/2025/04/20/oK6pncNCeWfIyE3.jpg

### status__backgroud_url

- 说明: 背景图片链接

- 类型: str

- 默认值: https://s2.loli.net/2025/04/20/nYN2kbs38Xc6zBj.jpg

### status__nickname

- 说明: 机器人昵称

- 类型: str

- 默认值: MuikaAI

### status__priority

- 说明: 指令优先级

- 类型: int

- 默认值: 5

## 注意

模板文件中使用了 TailwindCSS 的编译结果。插件通过 Playwright 渲染模板，首次部署需执行 `playwright install chromium`。
