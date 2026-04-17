# Local Deal Website

这是一个基于静态文件构建的本地生活团购网站。

## 在本地运行项目

### 方法一：使用 Node.js (推荐)
如果你已安装了 Node.js，请执行以下命令：
```bash
# 1. 安装所需依赖 (serve)
npm install

# 2. 启动本地服务器
npm start
```
启动后可以在浏览器打开 `http://localhost:3000` (或提示的本机端口) 以预览网页效果。

### 方法二：使用 Python (无需安装 npm)
由于当前环境可能未配置 npm，你可以使用 Python 自带的服务器来快速跑起来：
```bash
python3 -m http.server 8000 -d site/public
```
启动后请打开浏览器访问 `http://localhost:8000`。

## 部署上线

已经为你配置好了对应的 GitHub Actions 工作流（文件在 `.github/workflows/deploy.yml`）。
所有的代码只要推送到 `main` 分支，GitHub 就会自动把它部署在 **GitHub Pages** 上。

**配置指引**：
1. 访问你的 GitHub 仓库 (`test_web2`) 的 **Settings** (设置) 页。
2. 在左侧菜单点击 **Pages**。
3. 把 **Build and deployment** 下的 **Source** 修改为 **`GitHub Actions`**。
这样下一次推送时，系统就会自动为你构建并上线。

## 关于版本控制
项目根目录已经添加了 `.gitignore` 文件，自动忽略了如 `node_modules`、环境配置、暂存文件 (.pyc、__pycache__、.DS_Store 等) 等可能泄露隐私或无关的文件。
