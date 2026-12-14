# H2D Wiki 原文回溯部署包

来源：用户提供的 H2D_Wiki_Data.zip 内 wiki_articles.jsonl。471 个 doc_id 与 H2D_Dify_Wiki_1024.txt 中的 Wiki 编号完全一致。每个 Markdown 保留该 JSONL 的正文、图片引用、链接、表格与来源 URL。未重新抓取网站，也未逐一验证外链。

- `wiki/104.md` 等：按原始编号存放的 Markdown。
- `index.json`：编号、标题、相对路径、来源、Markdown 图片引用计数；仅用于核对，不需要运行时下载。
- `dify_extract_urls.py`：知识检索之后的 Code 节点，输入 results (Array[Object]) 和 base_url (String)，输出 wiki_ids (Array[String])、urls (Array[String])、matched_count (Number)。
- `dify_validate_http.py`：Iteration 内 HTTP 请求之后的 Code 节点，输入 body (String)、status_code (Number)，输出 markdown (String)。
- `dify_merge_originals.py`：Iteration 后的 Code 节点，输入 documents (Array[String])，输出 context (String)、loaded_count (Number)。

GitHub 建立私有仓库（先确认有权存储和使用原文）；本地在解压目录中 git init、git add .、git commit、git branch -M main、git remote add origin、git push -u origin main。私有仓库建议使用 GitHub Contents API 与只读 fine-grained token，HTTP Header Accept: application/vnd.github.raw+json，Authorization: Bearer <secret>，base_url 使用 https://api.github.com/repos/OWNER/REPO/contents。公开仓库仅在有权公开分发资料时使用 raw.githubusercontent.com/OWNER/REPO/main。API 默认读取默认分支。不要提交 token。

Dify: Knowledge Retrieval.result -> Code extract URLs -> Iteration (urls) -> HTTP GET (item) -> Code validate -> Iteration output (markdown) -> Code merge -> LLM。空数组或请求失败时使用原始检索片段降级，不能编造图片或链接。全篇原文较长时控制召回数量，后续改为章节级加载。
