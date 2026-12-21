# Changelog

All notable changes to this project will be documented in this file.

## [0.2.1] - 2026-12-21

### Features

- Support Python 3.15

### Bug Fixes

- **homework**: ExamBase 数字字段为 null 时回落默认值
- **ai**: Normalize null resourcesUrl to empty string in ResourceDetail

### Documentation

- 新增贡献指南
- 精简 README 开发说明
- 精简 README 并优化段落衔接

### Testing

- **homework**: 回归用例的 data 补充类型注解
- **ai**: Cover null resourcesUrl normalization in ResourceDetail

## [0.2.0] - 2026-11-25

### Features

- **captcha**: 添加易盾加密原语 codec
- **captcha**: 实现易盾协议层 getconf/get/check
- **captcha**: 添加验证码数据模型
- **captcha**: 添加 fp 格式校验
- **captcha**: 实现滑块缺口识别与 data 编码
- **captcha**: 添加点选识图客户端
- **captcha**: 实现点选 data 编码与坐标换算
- **captcha**: 添加 captcha 配置项与可选依赖
- **captcha**: 实现求解编排 CaptchaService
- **captcha**: 异常携带请求上下文
- **captcha**: 视频遇到 -12 时自动过码并重试
- **captcha**: 启动时校验 fp 与识图配置
- **config**: 增加账户密码登录配置段与登录密钥
- **login**: 新增账户密码登录 API 封装
- **login**: 支持账户密码登录并抽取共用换票逻辑
- **cli**: Login 支持 --method password 与 -u/-p
- **login**: Cookie 失效时支持按配置自动登录

### Bug Fixes

- **captcha**: 移除网关不支持的 json_schema 输出约束
- **config**: 支持 fp 直接粘贴并自动处理反斜杠
- **zhidao**: 验证码 ev 改为 5 个 ID 重编码
- **homework**: 识别 code=-12 验证码并按课程级中止
- **login**: 登录页滑块按 452px 宽度提交验证码

### Documentation

- **api**: 补充易盾验证码与 validateSlideToken 接口
- **api**: 修正验证码 ev 与 referer 说明
- **api**: 补充知到作业验证码接口与 -12 响应说明
- **api**: 补充扫码迁移与账户密码登录接口
- 补充账号密码登录与自动登录说明
- **api**: 补充易盾滑块宽度 452 的说明
- **spec**: 补充验证码求解功能规格
- **design**: 补充 captcha 模块设计
- **tutorial**: 补充验证码 fp 采集教程并更新 Q11
- **readme**: 补充验证码自动求解与考试高分说明

### Refactor

- **login**: 扫码登录接口迁移至 user.zhihuishu.com/zhsuser

### Testing

- **captcha**: 添加验证码模块单测
- **cli**: 锁定密码登录凭据来源规则

### Miscellaneous

- **deps**: 同步 captcha 可选依赖
- **captcha**: 输出验证码上下文的诊断日志
- **privacy**: 匿名化测试与文档中的真实个人标识

## [0.1.6] - 2026-11-22

### Features

- **cli**: -l 改为按视频时长计，配额用完即停课 (**BREAKING**)

### Bug Fixes

- **ci**: Setup-uv 等 action 改用具体版本号
- **video**: 修复经典课程心跳累计与暂停回滚
- **video**: 心跳按累计学习时长推进并支持位置回绕

### Documentation

- **api**: 引入 OpenAPI 文档构建工具与首批接口描述
- **api**: 版本跟随 pyproject，示例数据脱敏
- **api**: 补充 30 个接口描述并统一示例占位符
- **api**: 补全知到视频弹窗与断点接口字段
- **api**: 补充登录、AI 课程与 Hike 接口
- **api**: 重写 README 为标准项目文档
- **pr**: 提示新增接口需同步 docs/api
- **api**: 补充两种视频心跳的 sdsew 字段布局
- **api**: 同步两种视频心跳的 sdsew 字段顺序

### Miscellaneous

- **api**: 用 GitHub Actions 自动构建 API 文档
- **api**: 加 Redocly lint 与 OpenAPI 3.1 兼容修复
- **api**: 升级 action 到支持 Node 24 的版本
- **api**: 部署 API 文档到 GitHub Pages

## [0.1.5] - 2026-11-04

### Features

- **ai**: KnowledgePoint 解析 freeExam 免考标记
- **homework**: 可配置是否跳过免考知识点
- **ai**: 流式总超时与空闲超时可配置并校验大小关系

### Bug Fixes

- **ai**: 归一化非文件类资源的 resourcesFileId 空值
- **ai**: FreeExam 空值归一为 0
- **session**: 探活前用 CAS 换票建立 onlineservice 会话

### Documentation

- **design**: 修复 Prompt 模板 Mermaid 图节点标签反引号渲染错误
- 补充免考跳过与作业配置项说明
- 更新 Cookie 恢复与登录态校验说明
- 同步 CAS 换票的会话校验流程
- 同步超时配置与登录态判定说明
- 新增 GIT.md 并清理过时与失效的文档描述
- 重组 design 章节并移除 linter 中的 Git 规范正文
- 将 GIT.md 移入 docs 并修正引用路径

### Refactor

- **cache**: 移除已弃用的 BaseQuestionCache JSON 缓存基类
- **ai**: 统一知识点遍历并修复直接模式主题缺失
- **cli**: 拆分 Cookie 恢复与会话校验

### Testing

- **cli**: 覆盖会话校验三态与本地 Cookie 恢复

### Miscellaneous

- 修正发布工作流注释中的 Git 规范引用

## [0.1.4.3] - 2026-10-14

### Bug Fixes

- **zhidao**: 原样发送弹窗题 questionIds，修复 lessonPopupExam 返回 -1
- **ci**: Pin Python version range so lxml stops building from source
- **zhidao**: 修复进度条 answering 不可达，补弹窗题调试日志
- **zhidao**: 停机原因写入日志文件，不再只打 stdout
- 补齐 Hike/CLI 的停机与失败日志

### Documentation

- Add GitHub project links to package metadata and a star request to READMEs
- Add package project links, README star request, and tidy pyproject comments
- Add project links and star request
- **zhidao**: 同步弹窗题 questionIds 的真实类型
- 记录 -12 停机日志可观测性与真机实测，教程补验证码恢复路径（Q11）

### Styling

- 删掉复述代码的注释

### Miscellaneous

- 新增 tests-gate 聚合门禁，固定 Tests & Coverage 检查名以匹配分支规则集

### Reverted

- Remove project urls and README star request

## [0.1.4.2] - 2026-09-23

### Features

- **cli**: Add zhs --version / -v backed by package metadata
- **cli**: Add zhs --version / -v and sync dev after release

### Testing

- **cli**: Strip ANSI codes when asserting --version appears in help
- **cli**: Make --version help assertion robust to ANSI colors

### Miscellaneous

- **release**: Fast-forward dev after publish and keep uv.lock version in sync

## [0.1.4.1] - 2026-09-23

### Bug Fixes

- **release**: Keep single blank line when inserting changelog section
- **release**: Accept 3- or 4-segment versions when preparing a release

### Documentation

- Highlight pip install zhs as the quickest start and document new release flow

### Miscellaneous

- **release**: Generate changelog before tagging via prepare-release workflow

## [0.1.4] - 2026-09-22

### Features

- **question_bank**: External question bank integration as LLM hint source
- **cli**: Accept only courseId for -c and resolve zhidao ids in one lookup (**BREAKING**)
- **video**: Precheck heartbeat before playback to surface captcha and time limit
- **config**: Rename use_zhidao_ai to use_builtin_ai and surface the effective AI provider (**BREAKING**)

### Bug Fixes

- Fix the zhidao progress bar and print chapter problems
- Try to add some anti-detection to prevent detection
- **config**: Remove duplicate QuestionBankConfig introduced by merge
- **homework**: Label degraded random answers and limit LLM retries to retryable status codes
- **llm**: Stop reader and close stream after early termination

### Documentation

- Add pull request and issue templates
- Update -c/--url parameter semantics

### Refactor

- SQLite 缓存重构 + CLI 命令式接口 + BeautifulSoup HTML 清洗

### Testing

- **cli**: Cover courseId-only -c and single-lookup resolution

### Miscellaneous

- **release**: Publish only latest changelog to release notes
- Bump version to 0.1.4
- **release**: Publish to PyPI first and write changelog back to dev
- **release**: Publish to PyPI before changelog sync

### Release

- V0.1.4（-c 参数语义、开播验证码预检、AI 答题失败可见性、LLM 流关闭）

## [0.1.3] - 2026-09-16

### Features

- **video**: Randomize playback speed and report interval to evade risk control

### Bug Fixes

- **video**: Repair corrupted import line in video.py

### Miscellaneous

- Bump version to 0.1.3

## [0.1.2.2] - 2026-09-02

### Bug Fixes

- Resolve mypy type errors in test files
- Correct mock URL in test and add empty course check in try_restore_cookies
- Avoid infinite redo loop by consuming attempt quota in homework worker

### Documentation

- Translate README to English and add Chinese version

### Miscellaneous

- Bump version to 0.1.2.2

## [0.1.2.1] - 2026-06-24

### Features

- Initial project setup
- **homework**: Add zhidao homework feature
- **homework**: AI homework sync refactor, python-pptx, fix all tests
- **homework**: Add AI course exam function
- **homework**: AI play/homework decouple + schedule/threshold progress control
- **release**: Add git-cliff changelog automation, bump version to 0.1.1

### Bug Fixes

- **homework**: Update config and fix print format
- Resolve ruff lint errors in test file
- Update tests for new nested config structure
- **video**: Squash merge refactor/performance - video progress regression fix + P0 cleanup
- **deps**: Fix develop dependency
- **ci**: CI compatibility - mypy cross-platform, uv.lock dev deps, dependency-groups
- Ppt workflow fix
- 统一缓存key格式、滑块验证立即停止、AI play资源进度条
- Hike API 测试字段名修正 (status → code)
- Fix the version
- Fix the version
- Fix the version

### Documentation

- Update README with pip install and custom AI recommendation

### Refactor

- **cli**: Merge from refactor/cli branch
- Restructure project layout

### Styling

- Format homework_service.py
- Format homework_service.py

### Testing

- Add more tests

### Miscellaneous

- Update .gitignore

## [0.1.2] - 2026-06-24

### Bug Fixes

- 统一缓存key格式、滑块验证立即停止、AI play资源进度条

### Documentation

- Update README with pip install and custom AI recommendation

### Styling

- Format homework_service.py

### Miscellaneous

- Bump version to 0.1.2
- Bump version to 0.1.2

## [0.1.1] - 2026-06-23

### Features

- Initial project setup
- **release**: Add git-cliff changelog automation, bump version to 0.1.1

<!-- generated by git-cliff -->
