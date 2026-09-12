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

当前版本需配合 Muika-After-Story 1.5.2 的记忆接口使用。

“当前会话上下文用量”显示估算已用 token、模型总窗口和百分比，例如 `12.5K / 131.07K (9.5%)`。
已用量包含会话正文、附件和工作摘要；分母直接使用当前模型的 `context_window`，不扣除输出或协议预留。
该数值不包含人格提示、检索结果或工具定义，不等同于完整模型请求的用量。切换模型后重新计算，超过窗口时保留超过 100% 的数值。

日模型用量按千进位显示：K 为千、M 为百万、B 为十亿，最多保留两位小数；不足 1,000 时显示整数。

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
