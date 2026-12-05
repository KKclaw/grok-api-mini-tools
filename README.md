# grok-api-mini-tools

English first, 繁體中文在後 (Traditional Chinese follows below).

## English

**Status: not implemented, not tested.** This repository currently holds only the project structure, stub modules, and design notes for two small command-line tools built on the xAI API. The stubs raise `NotImplementedError`. No call to the xAI API has been made, and no tool has been run against it. Do not rely on anything here until a release says otherwise.

### Planned tools

| Tool | Intended purpose | State |
|---|---|---|
| `xpost2zh` | Summarize one X post into Traditional Chinese, naming the original author and keeping the source link | Stub, not implemented, not tested |
| `skill-lint` | Check `SKILL.md` files for valid front matter, optionally ask the API for a better description | Stub, not implemented, not tested |

The only code that works today is `config.load_api_key`, which reads `XAI_API_KEY` from the environment and has offline unit tests. It never contacts the network.

### The xAI API (from the official docs, read 2026-12-05)

- Endpoint: `POST https://api.x.ai/v1/responses`. Sources: https://docs.x.ai/docs/guides/chat and https://docs.x.ai/docs/api-reference
- Search tools (Web Search, X Search): https://docs.x.ai/docs/guides/tools/search-tools
- You need your own API key from the xAI console. API calls are billed by xAI; check the official pricing page before running anything that calls the API.

Details and the planned command-line contract are in `docs/design.md`.

### Your API key

Copy `.env.example` to `.env`, put your own key in it, and keep `.env` out of git (it is in `.gitignore`). This repository never contains a real key. If you ever commit a key by mistake, revoke it in the xAI console.

### Layout

```
grok-api-mini-tools/
├─ README.md
├─ LICENSE, LICENSE-docs
├─ .env.example
├─ .gitignore
├─ pyproject.toml
├─ docs/design.md
├─ src/grok_mini_tools/
│  ├─ config.py        reads XAI_API_KEY (implemented)
│  ├─ client.py        stub
│  ├─ xpost2zh.py      stub
│  └─ skill_lint.py    stub
└─ tests/test_config.py
```

### License

| Files | License |
|---|---|
| Code: `src/`, `tests/`, `pyproject.toml` | MIT, see `LICENSE` |
| Documents: `README.md`, `docs/` | CC BY 4.0, see `LICENSE-docs` |

Copyright 2026 KKclaw. This is not an official xAI project.

## 繁體中文

**狀態：尚未實作、未實測。** 這個 repo 目前只有兩個用 xAI API 的小型命令列工具的專案結構、stub 模組和設計筆記。stub 會丟出 `NotImplementedError`。我還沒有呼叫過 xAI API，也沒有對 API 跑過任何工具。在發布說明另有交代之前，請不要依賴這裡的任何東西。

### 規劃中的工具

| 工具 | 預期用途 | 狀態 |
|---|---|---|
| `xpost2zh` | 把一則 X 貼文摘要成繁體中文，標明原作者並保留出處連結 | Stub，尚未實作、未實測 |
| `skill-lint` | 檢查 `SKILL.md` 的 front matter，可選擇請 API 建議更好的描述 | Stub，尚未實作、未實測 |

目前唯一能用的程式是 `config.load_api_key`：從環境變數讀 `XAI_API_KEY`，有離線的單元測試，不會連網。

### xAI API（依官方文件，2026-12-05 查閱）

- 端點：`POST https://api.x.ai/v1/responses`。出處：https://docs.x.ai/docs/guides/chat 與 https://docs.x.ai/docs/api-reference
- 搜尋工具（Web Search、X Search）：https://docs.x.ai/docs/guides/tools/search-tools
- 你需要自己在 xAI console 建立 API key。API 呼叫由 xAI 計費，執行任何會呼叫 API 的東西之前，請先看官方價格頁。

細節與規劃中的命令列介面在 `docs/design.md`。

### 你的 API key

把 `.env.example` 複製成 `.env`，填入你自己的 key，並讓 `.env` 不進 git（已列在 `.gitignore`）。這個 repo 不含任何真實金鑰。如果不小心提交了金鑰，請立刻到 xAI console 撤銷。

### 目錄結構

見上方英文區的 Layout。

### 授權

| 檔案 | 授權 |
|---|---|
| 程式：`src/`、`tests/`、`pyproject.toml` | MIT，見 `LICENSE` |
| 文件：`README.md`、`docs/` | CC BY 4.0，見 `LICENSE-docs` |

Copyright 2026 KKclaw。這不是 xAI 官方專案。
