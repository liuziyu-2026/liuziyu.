# Global Storm Tracker Pro · 作者声明

- 作者：刘子裕
- AI 协作：豆包
- 项目：Global Storm Tracker Pro

本项目的界面、交互与实现由刘子裕主导，豆包参与代码生成与调试协作。

未经作者书面许可，任何复制、分发或再发布版本不得删除、隐藏或替换页面中的作者署名与署名校验逻辑。

## 署名机制

- `index.html` 的 `<meta name="author">`、`<meta name="ai-collaborator">` 与右下角可见署名必须保留。
- 缺少或替换署名时，页面会显示“未授权副本”并停止主程序。
- 署名节点被删除后会自动恢复。
- `.github/workflows/authorship-guard.yml` 会在每次 push / pull request 时运行校验；署名缺失或被替换，CI 直接失败。
