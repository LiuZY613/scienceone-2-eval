# [直接阅读《磐石 2.0 评测手记：高分来自哪个模型？》 ↗](https://liuzy613.github.io/scienceone-2-eval/)

[**浏览全部试题**](questions/README.md) · [**下载空白题包（ZIP）**](https://liuzy613.github.io/scienceone-2-eval/questions.zip) · [离线版 HTML](https://github.com/LiuZY613/scienceone-2-eval/raw/refs/heads/main/index.html) · [随文数据](data/) · [复核脚本](verify.py)

2026 年 12 月 29 日 · 独立评测

我想知道磐石 2.0 能否处理理论物理研究中的实际问题。从国科大 SEP 进入 ScienceOne 后，我能使用网页版对话，但在自己的账号页面里没有找到模型 API。之后，我通过理论物理用户群获得测试接口，用 OpenCode 完成了三轮评测。

## 高分能归给谁？

三轮主卷中，测试接口 `scienceone` 与 GPT-6.2 Sol 共同交卷的 19 题均获满分。另有两题因连接中断缺测。去掉客户端工具后，10 道物理小测中有 7 道正确交付，另外 3 道在输出上限处截断。

第二批实验固定消息开销后，46 条不同输入的用量都符合 o200k，公开 S1-Omni 分词器符合 7 条。报告还对照了流式输出边界、图片计量、论文原题和返回字段。

**这些成绩归于实测的网关入口。** 现有证据支持优先考虑 GPT 系列参与生成的可能，尚不能确定具体版本、上游服务商或是否存在多模型分流。评测没有通过中国科技云的 `S1-Omni` 接口或本地部署权重重跑同卷。

## 试题与配套文件

[题目目录](questions/README.md) 包含三轮主卷 21 题、V4 卷外挑战 1 题和物理小测 10 题。可逐题查看原文和程序修复题的初始源码，也可直接读取 [32 条完整用户提示](questions/prompts.jsonl)。[58 条接口实验输入](questions/probes.jsonl) 单独列出。

空白题包不含答卷和隐藏答案。各卷第 05 题需要评测方提供独立测量工具，ZIP 未包含原仪器服务。若想自行作答，请只下载题包，避免先读到下方的评分和答卷。

## 复核数据

下载仓库后，在项目根目录运行 `python verify.py`。脚本仅使用 Python 3 标准库，在本地核对网页与 12 份数据的一致性，并复算主要统计结果。无需 API 密钥。

- **逐题评分**　[V2.1](data/scienceone-score21.csv) · [V3](data/scienceone-score3.csv) · [V4](data/scienceone-score4.csv)
- **科研题回放**　[152 个场景](data/scienceone-scen.csv) · [5,120 条卷外预测](data/scienceone-rec.csv) · [10 道物理题](data/scienceone-phy.json)
- **第一批接口实验**　[词表](data/scienceone-vocab.csv) · [同网关对照](data/scienceone-control.csv) · [图片用量](data/scienceone-imgs.csv)
- **第二批接口实验**　[分词计数](data/scienceone-tokens.csv) · [流式计量](data/scienceone-streams.csv) · [相同文本的两次输出](data/scienceone-paired.json)

网页由原报告 `scienceone-final.html` 原样更名为 `index.html`，下载后可离线打开。文中的实验档案路径指向评测时的本地目录。仓库收录试题、随文数据和报告内的发版海报，群聊截图、个人凭据及完整请求日志未收录。数据含部分题面和答案，后续盲测应另选题目。

## 主要公开资料

[磐石 2.0 发布稿](https://ia.cas.cn/xwzx/ttxw/202607/t20260718_8251674.html) · [S1-VL 论文](https://arxiv.org/abs/2604.21409) · [S1-Omni 论文](https://arxiv.org/abs/2607.15686) · [公开权重](https://huggingface.co/ScienceOne-AI/S1-Omni) · [中国科技云调用手册](https://uni-api.cstcloud.cn/doc/llm/scienceone/#s1-omni)
