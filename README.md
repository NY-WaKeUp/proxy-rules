# proxy-rules

个人精简直连规则集（配合「伪全局」策略使用：仅私有网络与本列表直连，其余流量走代理）。

> **安全约定**：本仓库为公开仓库，仅保存公开域名分流规则，**严禁**提交任何代理节点、订阅链接、密码或个人凭据。

## 订阅地址

### Karing / sing-box（`.json` Rule Set）

- **GitHub Raw（推荐，无 CDN 缓存延迟，改完规则秒生效）**：
  ```text
  https://raw.githubusercontent.com/NY-WaKeUp/proxy-rules/main/sing-box/direct.json
  ```
- **jsDelivr 镜像（国内无代理冷启动备用，更新后可能有数小时缓存延迟）**：
  ```text
  https://testingcf.jsdelivr.net/gh/NY-WaKeUp/proxy-rules@main/sing-box/direct.json
  ```

### Clash / Mihomo / FlClash（`domain` YAML `rule-provider`）

- **GitHub Raw（推荐）**：
  ```text
  https://raw.githubusercontent.com/NY-WaKeUp/proxy-rules/main/clash/direct.yaml
  ```
- **jsDelivr 镜像（备用）**：
  ```text
  https://testingcf.jsdelivr.net/gh/NY-WaKeUp/proxy-rules@main/clash/direct.yaml
  ```

## Karing（iOS）配置步骤

1. `设置 → 分流 → 分流规则 → 编辑 → 自定义分流组 → +`，新建组 `MyDirect`（逻辑选 **OR**）。
2. 添加分项 **`Rule Set`**，粘贴上面的 `sing-box/direct.json` 链接并保存。
3. 回到 `分流规则`：
   - **私有网络** → 直连
   - **`MyDirect`** → 直连（排在兜底规则之上）
   - **CN / 国内直连** → 关闭（或改为当前选择，实现伪全局）
   - **Final（最终兜底）** → 当前选择（代理）
4. 在 TUN 和 DNS 设置中按需开启 **IPv6**。

## 日常维护

修改 `rules/direct.txt` 后运行生成脚本并推送即可：

```bash
python3 scripts/build.py
git add -A && git commit -m "update direct rules" && git push
```
