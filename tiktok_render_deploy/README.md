# Render 部署：TikTok 最新两个视频链接提取器

## 部署到 Render
1. 将本项目解压。
2. 上传到你自己的 GitHub 仓库（新建仓库后，把这些文件推送进去）。
3. 登录 https://render.com ，选择 **New → Blueprint**。
4. 连接 GitHub 并选择该仓库，Render 会读取 `render.yaml`。
5. 点击 Apply/Deploy，等待构建完成。Render 提供的 `*.onrender.com` 地址就是公网访问地址。

也可选择 New → Web Service，设置：
- Runtime: Python
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`

## 本地运行
```bash
pip install -r requirements.txt
python app.py
```
访问 http://127.0.0.1:5000

## 注意
- Render 免费实例可能休眠，首次访问需等待启动；免费额度/政策可能调整。
- yt-dlp/TikTok 的兼容性会变化，必要时更新依赖。
- 只尝试公开可访问的页面；不会绕过登录、私密账号、验证码或访问控制。
