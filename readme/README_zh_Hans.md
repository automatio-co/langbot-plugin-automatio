# Automatio

通过 [Automatio](https://automatio.ai) 让你在 LangBot 中搭建的机器人访问实时网络。

| 工具 | 作用 |
| --- | --- |
| `automatio_search_web` | 搜索网页：标题、地址、日期和简短预览 |
| `automatio_read_web_page` | 读取一个网页的正文 |
| `automatio_take_screenshot` | 网页截图，返回在有限时间内有效的链接 |
| `automatio_run_task` | 由独立的 Automatio 智能体自行搜索和阅读网页，并写出答案 |
| `automatio_get_task` | 查询之前任务的状态和结果 |

## 设置

1. 安装插件。
2. 在 [automatio.ai/integrations](https://automatio.ai/integrations?tab=api-keys) 创建 API 密钥。如需运行任务，请为该密钥开启智能体运行权限。
3. 在 LangBot 中打开插件设置并粘贴密钥。
4. 使用支持工具调用的模型。

## 说明

- LangBot 的工具调用上限为 180 秒。`automatio_run_task` 等待 150 秒，之后返回任务 ID，任务会继续运行，可用 `automatio_get_task` 查询。
- 调用会消耗密钥所属 Automatio 账户的积分，参见[价格](https://automatio.ai/pricing)。
- 搜索词、网页地址和任务内容会发送到 automatio.ai。插件不向 LangBot 申请任何权限，也不保存数据。

由 Automatio 背后的公司开发，MIT 许可证。
