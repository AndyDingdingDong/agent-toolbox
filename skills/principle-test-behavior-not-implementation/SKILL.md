---
name: principle-test-behavior-not-implementation
description: 编写、修改或保留测试时使用。断言使用者能观察到的行为。
disable-model-invocation: true
---

# 测试行为

何时使用：编写、修改或保留测试时使用。断言使用者能观察到的行为，不断言实现（implementation）细节。

测试要主张使用者通过公开接口（public interface）能看到的东西：返回值、错误、能读回的状态、对外部系统的影响。内部辅助函数、调用顺序和中间数据属于实现。

用两种假想改动检查每个测试。行为坏了，测试应当失败。只改内部、可观察结果不变，测试应当继续通过。

用具体输入走公开接口。期望值从需求来，不要从被测代码自己算出来。
