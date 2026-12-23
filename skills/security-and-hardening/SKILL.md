---
name: security-and-hardening
description: 处理不可信输入、登录鉴权、敏感数据和外部集成时，按威胁来加固。审查漏洞、依赖风险或隐私数据时也使用。
---

# 安全加固

外部输入按不可信处理，密钥不进仓库，授权检查不能省。先做威胁建模（threat model），再补控制措施。

## 步骤

1. 画出信任边界（trust boundary）：请求、表单、上传、回调、第三方接口、模型输出（LLM output），以及看起来像内部、其实由外部写入的值。
2. 写清要保护的东西：凭证、个人数据（PII）、资金操作、管理动作。
3. 在边界按 schema 校验输入，按最小权限（least privilege）授权。先确认身份（authentication），再确认这个身份能否操作这份资源（authorization）。只登录、不查资源归属，会留下越权（IDOR）。
4. 数据库查询用参数化查询（parameterized query），不要把用户输入拼进 SQL。输出编码（encode）防止 XSS；必须输出原始 HTML 时，先用允许名单做消毒（sanitize）。不要把用户数据交给 `eval` 或 `innerHTML`。
5. 密码用 bcrypt、scrypt 或 argon2 做哈希，不要明文保存。会话 cookie 设 `httpOnly`、`secure`、`sameSite`。跨站请求伪造叫 CSRF。外部通信走 HTTPS。
6. 响应带上安全头，例如 CSP、HSTS。CORS 只放行配置里的明确来源，不要对带凭证的请求使用 `*`。
7. 用户能影响的服务端请求要防 SSRF：限制协议和主机，拒绝内网和保留地址。登录接口要限流（rate limit）。
8. 密钥只放在环境或密钥管理里。错误信息不要泄漏内部细节和堆栈（stack trace）。日志不要写下密钥和完整敏感字段。
9. 新增依赖时查看已知漏洞和维护情况。对照 lockfile 跑依赖审计，例如 `npm audit`、`pip-audit`。不要自动执行会越出版本范围的强制修复。
10. 涉及个人数据时，核对收集范围、保存期限（TTL）和删除办法，并遵守适用的隐私要求，例如 GDPR、CCPA。PII 不要写进 telemetry。
11. 模型输出按不可信输入处理。提示词注入（prompt injection）不能靠系统提示词拦住，权限要在代码里执行。

对照 OWASP 常见风险看一遍：伪造、篡改、抵赖、信息泄漏、拒绝服务、权限提升。这套问法叫 STRIDE。

## 验证

- 不可信输入都经过边界校验
- 需要授权的操作都有检查
- 密钥没有写进代码或日志
- 查询已参数化，输出已编码
- 依赖审计没有未处理的高危问题，或已写明为何暂缓
