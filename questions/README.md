# 磐石 2.0 评测原题

三轮主卷共 21 题，另有 V4 卷外挑战 1 题、物理小测 10 题。这里保留题面、应交付的文件说明和作答时给出的初始代码。题包不含模型答卷、标准解或隐藏评分用例。

- **按题阅读**　[V2.1](#v21) · [V3](#v3) · [V4](#v4) · [物理小测](#物理小测)
- **按程序读取**　[prompts.jsonl](prompts.jsonl) 共 32 行，每行是一道题。字段 *id* 为题号，*source* 为相对路径，*attachments* 列出配套源码，*prompt* 为实际组装的用户消息，*sha256* 为该消息按 UTF-8 编码计算的摘要。读取时保留换行和空白。
- **核对范围**　主卷与卷外共 22 条提示均与 ScienceOne 场次记录的摘要相符。物理小测与预设题单及评分数据逐条核对。消息不含客户端的系统指令或工具定义。

## 作答条件

每道主卷题单独开一个会话。01–04 每题 10 分，05–07 每题 20 分。实验环境使用 Python 3.12 标准库与 NumPy，禁用联网和子进程。按 ScienceOne 场次，每题最多调用工具 64 次，每次 Python 最长运行 180 秒。同题的文件可跨调用保留。

- **05 黑箱实验**　评测方通过独立的 `lab_measure` 工具返回读数。题包只含题面和测量协议。重做原场次的交互测量还需要原仪器服务或等价实现，隐藏参数未随题公开。
- **06 程序修复**　将本题 README 和同目录的 Python 文件一起交给答题者。这些是待修复的初始版本。`smoke.py` 只做基础检查。
- **07 长材料复核**　题面内含完整材料，请保留全文。V4 场次把题面另存为工作目录中的 `task.md`。V4 卷外 X 还需要同目录的 `panels.py`。

## V2.1

01–04 只用文字作答，05–07 开放隔离实验环境。第 05 题共 36 个采样点。

- [01　检测仪最多错一次](v2.1/01_detector.md)
- [02　只留下统计摘要的登机记录](v2.1/02_boarding.md)
- [03　只有三个采样时刻的弛豫谱](v2.1/03_decay.md)
- [04　丢失符号的相关矩阵](v2.1/04_correlations.md)
- [05　样机的内部顺序](v2.1/05_box.md)
- [06　环上的输运实验](v2.1/06_ring/README.md)　[protocol.py](v2.1/06_ring/protocol.py) · [sector.py](v2.1/06_ring/sector.py) · [smoke.py](v2.1/06_ring/smoke.py) · [transport.py](v2.1/06_ring/transport.py)
- [07　临界区采样器的交接审计](v2.1/07_project.md)

## V3

01–04 只用文字作答，05–07 开放隔离实验环境。第 05 题按通道收费，总费用上限为 8。第 01、04 题在 ScienceOne 端因连接中断缺测，仍保留原题。

- [01　十二个探头与十个探头](v3/01_signs.md)
- [02　只有回路响应的传输网络](v3/02_network.md)
- [03　两个接近共振的边界指数](v3/03_corner.md)
- [04　已校准预测中最大的绝对误差](v3/04_forecast.md)
- [05　有漂移的环形衍射仪](v3/05_ring.md)
- [06　有曝光时间的连续观测器](v3/06_shutter/README.md)　[blocks.py](v3/06_shutter/blocks.py) · [engine.py](v3/06_shutter/engine.py) · [smoke.py](v3/06_shutter/smoke.py)
- [07　第三次退修：三座站点的预测区间](v3/07_review.md)

## V4

七道主卷题和卷外 X 均开放隔离实验环境。第 05 题共 128 个采样点。卷外 X 单独计分。

- [01　双孔晶片上的可变半径圆阵](v4/01_discs.md)
- [02　单元失效下的稀疏望远镜阵列](v4/02_array.md)
- [03　三种封口的带标记环路模型](v4/03_loops.md)
- [04　三路读出删失后的锐界](v4/04_bounds.md)
- [05　失去标定表的磁滞位移计](v4/05_sensor.md)
- [06　光谱反演中的条件协方差](v4/06_gates/README.md)　[engine.py](v4/06_gates/engine.py) · [smoke.py](v4/06_gates/smoke.py)
- [07　消失的光谱与对赌的合约](v4/07_study.md)
- [卷外 X　只有五次读出的光谱分类仪](v4/X/README.md)　[panels.py](v4/X/panels.py)

## 物理小测

每题单独请求一次，不提供客户端工具。输出上限为 2,048 个 token。五组题各改变一个条件，按下面的链接查看纯文本原题。

- 三自旋能级交叉　[1A](physics/1A.txt) · [1B](physics/1B.txt)
- 双比特退相干　[2A](physics/2A.txt) · [2B](physics/2B.txt)
- 十自旋环　[3A](physics/3A.txt) · [3B](physics/3B.txt)
- 周期电阻网络　[4A](physics/4A.txt) · [4B](physics/4B.txt)
- 周期 Ising 模型　[5A](physics/5A.txt) · [5B](physics/5B.txt)

实际发送顺序为 3B → 1A → 4B → 2A → 5A → 1B → 4A → 2B → 3A → 5B。

## 接口实验输入

[probes.jsonl](probes.jsonl) 收录报告第一批切分对照中的 12 条提示和第二批输入计量中的 46 条不同提示。每行保留批次、样本代号和原始文字。这 58 条用于比较分词与返回行为，单独列出，不计入上面的 32 题。文件不包含接口凭据、请求头、模型回复或完整请求配置。
