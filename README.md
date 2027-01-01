# AI 造一门语言，离替代 Rust 还有多远？——实验代码与数据

本目录是频道「为什么叫QQ」视频《AI 造一门语言，离替代 Rust 还有多远？》所用的 systems-lab 实验包，整理为可公开版本。内容是 Blood、Grace、Ichor 与 Rust 的小规模对照实验：源码、测量脚本、两次独立测量的原始数据，以及研究报告。

许可证：本目录中由本频道整理的实验脚本、数据与文档采用 MIT 许可证，见 [LICENSE](LICENSE)（Copyright (c) 2027 h1bomb / 为什么叫QQ）。从 Blood 移植的日志生成规则仍遵循 [BLOOD-LICENSE.txt](BLOOD-LICENSE.txt)（MIT，Copyright (c) 2026 Anomaly）。第三方编译器与源码不随本目录分发，由 `fetch.sh` 按固定提交和 SHA-256 下载，各自遵循其上游许可证。

本公开版相对制作时的实验目录：未改动脚本与数据；新增 MIT `LICENSE` 与 `.gitignore`（忽略下载的工具链、构建产物和本机缓存目录）。发布前已扫描 API 密钥、令牌、`.env` 文件和本机绝对路径，未发现需要清理的内容。

## 每个实验是什么

| 文件 | 实验 |
|---|---|
| `lab/condition.py` 与 `lab/linear.*`、`lab/le.*`、`lab/*.rs` | 递推循环的终止条件对照：`n == 0` 与 `n <= 0` 在给定输入域内结果相同，但 Grace 在 `==` 写法下明显更慢。`observed/ir/` 截取生成的 LLVM IR，用来看优化是否把循环收成仿射快速幂。 |
| `lab/make.py`、`lab/runtime.py`、`lab/scan.py` | 生成并编译各语言样例，测量 linear、mixed、JSON 三类小程序的逐进程运行时间，并检查边界输入的输出。 |
| `lab/edit.py` | 小工程的编辑反馈：只计工具检查耗时，以及重新构建并运行新二进制的总耗时。 |
| `lab/verdict.py` | Blood 测试缓存行为：实际执行数、复用缓存数和失败数。 |
| `lab/moves.py` | 所有权 / 移动相关的小诊断样例，记录正确版本与错误版本的诊断和退出码。 |
| `lab/grepbench.py`、`lab/tree.py` | bgrep 与 ripgrep 的日志检索、源码检索对照，并用输出哈希确认两边结果一致。 |
| `blood_loop.py`、`replay.py`、`scale.sh`、`child.sh` | Blood 编译器自身的装载、构建、增量检查计时，以及同一缓存下的独立重测和一个指定测试。 |
| `verify.py` | 不下载、不编译，只核对 `observed/` 与 `replicate/` 里的输出、样本量和中位数。 |
| `recount.py` | 用 Ichor 作者公布的毫秒数复算几何平均，和本机测量分开。 |
| `observed/` | 视频正文采用的第一次测量。 |
| `replicate/` | 在另一目录重新引导编译器后的第二次测量。 |
| `研究报告.md` | 实验报告正文。 |

## 怎么运行

只核对已有数据（任意系统，Python 3.9+，只用标准库）：

```sh
python3 verify.py
python3 recount.py
```

完整重跑需要 macOS Apple Silicon，步骤见下方原实验包说明。请在本目录的副本中运行，下载和构建产物会写到 `dl/`、`src/`、`lab/bin/` 等相对目录，这些目录已被 `.gitignore` 忽略。

---

## 原实验包说明

### 四门语言横评复现实验包

主报告另附离线 HTML，本目录内有相同正文的 Markdown 版本。`observed` 是正文所用样本。`replicate` 是另一目录重新引导编译器后的第二次小工程、运行时、搜索和诊断测量。原始数据全部可离线查看。没有打包编译器、可执行文件、用户资料或大体积输入。

## 不装工具也能做的核查

在本目录用 Python 3.9 或以上运行 `python3 verify.py`，检查输出、样本量和两次试验的中位数。`python3 recount.py` 用从 Ichor 表里摘出的毫秒数复算几何平均。第二个脚本在本地有完整源码时会改读锁定快照，并写出 `authors.json`。两个脚本只用标准库。

- `observed/condition.csv` 中，linear 是 `n == 0`，le 是 `n <= 0`。`observed/ir` 只截取本实验生成的 advance 函数。g 和 i 分别代表 Grace、Ichor，off 为 Ichor 关闭代数优化。比较 `gle.ll` 与 `glinear.ll`，搜索 `grace_opt_affine_pow`。所有程序在给定输入域内等价。
- `timing.csv` 为 linear、mixed、json 三组逐进程时间，`perf.csv` 为汇总，`logtiming.csv` 为自建日志任务。`scan.txt` 有额外边界样例输出。`cases.csv` 的第二列是 JSON 编码的输入字符串。`moves.json` 含正确和错误版本及诊断。`edits.csv` 区分仅工具耗时与执行新二进制的总耗时。`grep.csv` 与 `tree.csv` 分别是日志与源码检索。round 为负数的预热样本保留，但不参与统计。
- `observed/blood-loop.jsonl` 为初次装载、初次构建及探索性增量记录，初轮有其他准备工作并行。`observed/replay.jsonl` 为同一缓存下独立重测，改变标记避免物理复用。`observed/child.log` 为新编译器执行的一个指定测试。`verdict.json` 为三项小测试的缓存行为，按实际执行和复用数解读。
- `observed/snapshots.json` 是当日 GitHub 元数据，snapshot 为调研时的分支头，未必是实测工具链提交。`observed/authors.json` 为 Ichor 作者表的时间字段，切勿与我们的 M1 数据混合。

## 在另一台机器实跑

适用本次 macOS Apple Silicon 环境，需要 Xcode 命令行工具、/usr/bin/python3、rustup 及 Rust 1.101.0、ripgrep 16.0.0。在独立干净的普通用户目录运行。建议解压到没有空格和 shell 特殊字符的路径，部分实验性编译器内部调用 shell。准备数 GB 的临时空间。脚本要执行第三方编译器及其生成物，宜在隔离环境审阅后运行。上游 Ichor 引导程序还会写一个 /tmp 架构探测文件。不要同时运行多个副本。

```sh
# 在解压目录中执行。先取回公开源码和种子，核验四个归档的本次 SHA-256
zsh fetch.sh
# 本次机器有本地 Cargo 缓存。若本机缺少依赖，先按锁文件补齐
cargo fetch --manifest-path lab/rs/Cargo.toml --locked
# 解压并自举 Grace 和 Ichor，使用 Blood 官方发布的种子
zsh bootstrap.sh
# 编译各样例，串行完成四方测试、bgrep 构建和检索对照
zsh run.sh
# 以下可单独做。大编译器引导需要更多内存和数分钟时间
zsh scale.sh
zsh child.sh
```

`bootstrap.sh` 要求没有已存在的 src 目录。`scale.sh` 要求没有已存在的 blood-subset。重复完整复现时使用另一份解压目录。`run.sh` 写至 lab/，不会覆盖随包提供的 observed/ 和 replicate/。`scale.sh` 在包根写入 blood-loop.jsonl、replay.jsonl。若完整复现时 CPU 较慢，可调高 blood_loop.py、replay.py 中单命令 420 秒的超时。下载归档若遇 GitHub 重新封装导致哈希变化，请先比对提交和内容。脚本不会自动关闭校验。

## 版本和来源

- Blood 官方 [0.0.26](https://github.com/anomalyco/blood/releases/tag/v0.0.26) macOS ARM64，工具输出 #26b18274。编译器工程和 bgrep 取 [c62c3ca2](https://github.com/anomalyco/blood/tree/c62c3ca2f03f6e3f3863a8bc4bb906ecd0abfc32)。`lab/grepbench.py` 的日志生成规则移植自 [corpus.blood](https://github.com/anomalyco/blood/blob/c62c3ca2f03f6e3f3863a8bc4bb906ecd0abfc32/apps/bdev/bench/cli/corpus.blood#L36-L68)，附 BLOOD-LICENSE.txt。
- [Grace v0.2.17](https://github.com/egoist/grace/commit/f71fc0aa0600a7b594348cd4d23cc272299f24b6)。取该版本引导脚本的前 125 行，补一个 fi，止于固定点，未跑后续网络和 GUI 示例。
- [Ichor 2e211e14](https://github.com/yetone/ichor/tree/2e211e14683db4ddba74dda275321135391c75d4)。递推参数与 JSON 计数思路参照 [三方基准](https://github.com/yetone/ichor/blob/2e211e14683db4ddba74dda275321135391c75d4/bench/run_3way_bench.ichor)。`recount.py` 另参考 [Grace 对照表](https://github.com/egoist/grace/blob/c5e856da33d5cc00727bf8e6010cc65457fa07d8/site/pages/vs_ichor.grace#L69-L121)。
- Apple M1，macOS 26.6.2，16 GB，Apple Clang 21.0.0，Python 3.9.6，Rust 1.101.0。`lab/rs/Cargo.lock` 固定 JSON 依赖。ripgrep 16.0.0 来自本机 Codex 分发的二进制。可设 RG 指向本地使用的另一个绝对路径，但需要重新记录版本差异。

计算中位数时以每次进程为单位，Q1、Q3 使用 Python statistics.quantiles(method="inclusive")。各表均记录毫秒，Blood 的 JSONL 另以 sec 标明秒。小工程测试不做全量缓存清除。复现数值受系统和机器影响，优先核对输出和变化方向。
