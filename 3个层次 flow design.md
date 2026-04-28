# overall
- 这个网站的目标不是让用户每次打开记录使用，而是一个tutorial，在这个tutorial里面用户可以学会怎么更快进入心流模式，再结合一些工具(google sheet记录，pomodoro计时器)搭建属于自己的心流步骤。
- 整个网站全部用流畅自然的英语呈现
- 用streamlit + css来做网页部分的设计，用户SETUP LAYER填写的信息，最后收集完输出一个organized output，可以直接放入Google sheet
- 分为两个model：
	- 一个是教程mode，详细解释每一步为什么这么设计、理论依据，把引用的论文和理论依据放在一个小卡片里面显示，并且配上正式的APA citation，因为这个要用作我的presentation demo；
	- 一个是实际使用的mode，去除这些解释，更加简洁明了，步骤清晰
- 具体的example参见分类给example.md

# 【SETUP LAYER】— 第一次使用时完成，之后不需要重复

### S1. 设定你的Personal Ritual / Trigger

设定一个进入flow的consistent ritual/trigger，比如：
两个预设选项可以选择：
- "3 deep breaths"
- 打开本子写下："现在是xx日期xx时刻，我打算开始做xx" 
- 把手机放到抽屉里

### S2. 设计你的Reward Pool

用户自己分层设置reward：

- **小奖励池**（每个Pomodoro结束）：设置一些neutral reward，比如喝水、拉伸一下、看远方
- **大奖励池**（完成整个任务）：听喜欢的歌、吃一颗糖等等 每次随机从不同池子抽取

### S3. 记录你的习惯性工作规律

了解自己什么时间段最清醒、最适合高强度认知工作（一般是早上），如果不是很熟悉，可以先填一个粗略的自我评估，后面这个认知会在后续的记录和反思过程中不断提升

### S4. 选择你想要进入flow的事情的类型
后面的例子都根据这个选择来举
- **生产型 Generative** 从零开始产出内容，目标是quantity和raw output，不追求完美。
- **精炼型 Refinement** 已有raw material，需要修改、优化、完善。目标是quality提升，不是产出新内容。
- **理解型 Comprehension** 需要深度处理、内化信息，输出是理解本身或笔记。
- **问题解决型 Problem-solving** 目标明确但路径不清晰，需要持续推进直到得出结论或解法。
→ 这里mention：creative work也需要一个time limit和working routine，**boundary可以激发creativity**
# 【SESSION LAYER】— 每次使用都要走的流程

## ▌BEFORE FLOW

### B1. 心理状态检查
情绪有没有负债？有没有悬而未决的事？→ 写下来park it
看这些事情里面有没有比你想要进入flow的事情，更紧急需要立刻处理的，如果有就先处理。
如果没有的话，把这个放一边进入下一步

***Attentional Control Theory**（Eysenck et al., 2007）——焦虑和情绪负担会占用working memory的认知资源，直接压缩你能分配给任务的注意力容量。
### B2. 环境状态检查
- 找一个安静的环境，确保没有外界干扰
- 关闭手机电脑所有通知，放到看不见的地方，关闭电脑其他暂时不用的tab
- 确保空气流通，光线充足
- 可以去自习室或者图书馆，来更motivated
- 准备好水，电脑充好电，桌面上只放需要做的事情
你可能会觉得这个环境很无聊，但是：
> _"Boredom is the gateway to immersion"_——无聊不是要逃避的状态，而是进入更深专注的入口

### B3. 身体状态扫描
- 扫描身体，有没有可以立刻解决的需求：太热太冷太饿？环境空气是否流通？坐的位置是不是不舒服？
- 解决所有可以立刻解决的需求
- 在进入心流之后，尽量保持body stillness：**less body noise = more brain bandwidth**
***Embodied Cognition**研究方向（Wilson, 2002）——身体状态和认知表现之间存在双向影响，身体的不适信号会持续占用感知资源。*
### B4. 执行你的Ritual → 进入During

---

## ▌DURING FLOW

### D1 + D2. Clarity + Difficulty

**Step 1｜定义任务** 在开始之前，花2分钟想清楚：这件事大概怎么做，有哪些步骤？ 然后用这个格式写下来：**action + quantity**（time暂时留空） → 目的：让PFC从"做什么"切换到"怎么做"，减少进入任务时的启动阻力
***Task-switching cost**研究（Monsell, 2003）——在任务开始阶段，如果目标还不清晰，大脑需要同时处理"决策什么"和"执行什么"两个层级，认知负荷显著上升。提前想清楚步骤，就是把这个决策成本从flow session里移出去。*
根据任务类型显示对应example

**Step 2｜校准难度和时间**（核心交叉步骤）

两个问题同时回答：

**Q1: 这个任务对你现在来说有多难？（1-10）**
- < 6分 → 太简单，见调整方案A
- 7分左右 → 合适
- > 8分 → 太难，需要拆分
目标区间是 **7/10左右**——这是challenge-skill balance的甜蜜点，轻微的discomfort会让dopamine持续分泌
***Dopamine and prediction error**（Schultz, 1997）——dopamine的分泌不是来自奖励本身，而是来自"预期可以达成但还没达成"的状态。难度7/10恰好制造了这种持续的prediction error loop，让大脑保持engaged。这也解释了为什么太简单（没有uncertainty）和太难（预期失败）都不能维持dopamine。*
你需要了解自己当前的skill level，这个了解程度会在记录和反思的过程中不断提升，详细会在after flow里面讲到

**Q2: 类似任务你历史上平均花多久？**
- 有历史数据 → 直接用这个数字
- 没有历史数据（Uncertain）→ 输入你的估计，系统自动乘以系数（熟悉任务×1.5，复杂任务×2-3）

系统根据两个答案给出判断：
这里的时间是系统乘以系数之后的时间

| 情况               | 判断   | 处理                                                           |
| ---------------- | ---- | ------------------------------------------------------------ |
| 难度>8 或 时长>90min  | 任务太重 | 拆分子任务 → 重新回答Step 2                                           |
| 时长<15min         | 任务太轻 | 建议换任务，这个放碎片时间做（因为进入心流本身需要至少10-15分钟的预热，为一个15分钟的任务进入flow是不划算的） |
| 难度<6             | 太无聊  | 选择调整方案A（见下）                                                  |
| 难度6-8，时长15-90min | ✅ 合适 | 进入Step 3                                                     |
_为什么是90分钟？_ 一般高强度认知工作在90-120分钟后效率会明显下滑

**调整方案A（难度不够时，三选一）：**

- 缩短时间（系统自动-15%，和自己竞速）
- 提高质量标准（用户自己写）
- 增加限制条件（用户自己写，e.g. 不用AI、不查资料） → 选完直接进入Step 3，不需要重新打分

每类任务有不同的"太简单"解法,见example
**Step 3｜锁定目标，写便利贴** 系统生成最终格式：**action + quantity + time** 把它写在便利贴上，贴到电脑上，然后关掉这个页面。
原因：离开页面本身防止分心, 写字是一种启动仪式感
**Step 4｜执行Ritual，开始** 执行你在Setup时设定的ritual，然后开始计时。

flow开始：**One task, one screen, one sound** — flow state requires dopamine conservation

音效建议：
- Pink noise → 适合阅读
- White noise → 适合深度思考

(熟悉这个过程之后可以直接进入写便利贴的步骤)

### D3. Feedback Loop — 人工创造反馈

**为什么需要人工反馈？** Creative work和运动、游戏不同，没有天然的即时反馈，所以需要自己制造。

**反馈机制一：物理划掉** 把写在便签上的任务物理cross off——这个动作本身会给大脑一个明确的完成信号

**反馈机制二：用Timer制造轮次感** 推荐Pomodoro小插件（结束时会喷出彩带） → 每个Pomodoro结束，随机从小奖励池抽取一个neutral reward（喝水、拉伸、看远方） → 完成整个任务，随机从大奖励池抽取一个reward

**Pomodoro之间的休息怎么保护flow状态？** 休息时**不看手机、不看社交媒体**，可以拉伸/看窗外/喝水——这时候大脑的默认模式网络（DMN）正在后台整合信息，中断它会影响下一轮的深度专注
***Raichle et al. (2001)**——DMN在non-focused状态下活跃，负责整合信息、产生联想和创意连接。Pomodoro休息时保护DMN不被打断，实际上是在保护创意工作的后台处理过程。这对drama、编曲、写作类的用户尤其重要——他们的很多想法是在休息时"冒出来"的，不是偶然。*
**反馈机制三：身份认同语句** James Clear在《Atomic Habits》里提出，最持久的习惯来自身份认同而非奖励。 → 在完成记录时，系统生成一句："你今天是一个___的人" → 用户可以在完成后自己总结，表扬自己

---

## ▌AFTER FLOW

### A1. 明智的退出时机

- **Never stop when exhausted**
	- 具体信号：当你开始反复看同一句话却看不进去，眼神无法聚焦，感觉脑子懵懵的，就是该停的信号
- Stop when progress is visible, energy is still there
- 这样做可以build dopamine anticipation——让你的大脑下次主动想要回到这个状态

### A2. 结束仪式（Closing Ritual，约10秒）

研究显示，工作和休息之间缺乏明确边界是导致rumination（脑子停不下来）的主要原因。

添加一个10秒的结束动作：
- 写一句："这个任务我完成了，下一步是___"
- 然后物理关闭app或翻转手机

这句话的作用：防止**Zeigarnik Effect**（未完成事项会在脑子里持续循环）——写下"下一步"，告诉大脑这件事有着落了，可以真正切换状态
*Zeigarnik (1927)——未完成的任务会在记忆中保持激活状态，持续占用认知资源。写下"下一步是___"的作用是给大脑一个closure信号，让它可以真正释放这个任务。这个机制后来被Masicampo & Baumeister (2011)的实验进一步验证——写下具体计划后，未完成任务对认知的干扰会显著降低。*
*Boundary theory（Nippert-Eng, 1996）+ 更近的研究Sonnentag & Bayer (2005)——心理脱离（psychological detachment）是工作后真正恢复的必要条件，缺乏明确的边界是导致rumination的主要原因之一。Closing ritual的设计直接来自这个理论。*

### A3. 记录与反思（约5分钟）

记录内容：
记录在Google sheet，可以keep track on
- 这次的task difficulty评分
- 时长：预估 vs 实际
- "进入心流了吗？" → yes / partial / no
- 如果选择partial或no，让user选择可能原因：手机通知 / 思维游荡 / 外部打扰 / 任务本身太难或太无聊
（提供一个Google Sheet模板链接，用户复制到自己的Drive使用）
记录的意义：

- 积累经验，不断在record → reflect的feedback loop里tuning
- 看到自己的变化，更有成就感

定期分析数据，寻找规律，比如说：什么时候工作效率最高，同类任务大概需要的时间，预估时间和实际耗时是否一致，什么难度的任务最能带来心流，最常被什么干扰（比如说如果是手机通知，就在想要专注的时候打开免打扰模式）
系统不自动做这些分析，但是给示例，用户可以朝着这些方向分析：
- _"你在上午10-12点完成任务的心流比例是下午的2倍"_
- _"你预估时间平均比实际短40%，比上个月的55%有改善"_
- _"难度评7分的任务，你的心流成功率最高（68%）"_

### A4. Recovery

link to life layer

# 【LIFE LAYER】— 长期方向，不是步骤

把flow融入lifestyle，需要调整整体生活方式：

- 固定睡眠时间，确保7-8h高质量休息
- 保持运动
- 减少碎片化信息摄入
- 清淡健康、营养均衡的饮食，少吃高盐高糖高油的食物
- 对当下有觉察，对你把时间花在哪里有觉察
- 明确你短期和长期的目标，了解你的人生和手上事情的priority -如果你想要进入心流的事，就是对你来说high priority，能够有助于个人成长的事情，那就会更有motivation，更容易
- 不要让自己有情绪负债，不要处于紧张\焦虑\自责之中，尽早开始规划和完成任务

积极健康的生活方式会增大进入flow的可能，而flow会带给你更大的满足和成就感，形成良性循环。

---
**closing statement** 一个卡片只显示在教程mode里面

Flow is not talent — it’s a system:  
engineered clarity, controlled difficulty, protected dopamine, and repeated ritual.

When you iterate on this system and make it your own, flow stops being something you wait for —  it becomes something you can enter, anytime.

Most people live in distraction.  
But when you start stacking flow sessions, your experience of time changes —  
from hours lost, to moments deeply lived.

Flow rewires your brain.  
It builds confidence, accelerates learning, and creates a sense of meaning through growth.

And it doesn’t stop at work.  
You can bring it into training, relationships, creativity — even rest.

So the goal isn’t just to experience flow more often.  
**It’s to design a life where flow is the default — not the exception.**

Because in the end, flow doesn’t just make you more productive.  
**It makes your life richer.** Hope this tutorial can help you enter flow whenever you want!