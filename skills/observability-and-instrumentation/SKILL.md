---
name: observability-and-instrumentation
description: 给生产路径加上日志、指标、追踪或告警，让事后能查清系统做了什么。新功能要上生产、或上次故障因为缺少数据而查不清时使用。
---

# 让运行情况看得见

上线后查不清的功能，等于还不能运营。观测（observability）和埋点（instrumentation）跟功能一起写，不要留到出事后再补。系统对外发出的这些信号合称 telemetry。

正在排查眼前这次故障时，走 `debugging-and-error-recovery`。这里补的是下次能查得动的数据。

## 步骤

1. 先写下值班（on-call）时会问的两到四个问题。
2. 为这些问题加上结构化日志（structured log）、必要指标（metric）和追踪（trace）。指标说明出了问题，追踪说明卡在哪一段，日志说明为什么。追踪里的一段调用叫 span。日志带上请求或任务标识（correlation ID / request ID），不写密钥，也不写 PII。
3. 日志级别分开用：error、warn、info、debug。告警对准使用者能感到的症状，不要只对机器内部噪声报警。延迟看 p95、p99。项目若有 SLO，告警阈值跟 SLO 对齐。
4. 上线前确认这些信号真的能查到。

## 验证

- 关键路径失败时能从日志或指标定位
- 日志里没有密钥和完整敏感字段
- 告警对应真实症状
