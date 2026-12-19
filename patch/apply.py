#!/usr/bin/env python3
"""Apply the Obsidian Git v2.40.0 Chinese localization patch to an upstream main.js.

The patch is intentionally tied to the bundled file from upstream release 2.40.0.
If any expected upstream snippet is missing, the script aborts instead of writing
a partially localized bundle.
"""
import argparse
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--upstream", required=True, help="Path to the unmodified upstream v2.40.0 main.js")
parser.add_argument("--output", default="main.js", help="Output path for the localized bundle (default: ./main.js)")
args = parser.parse_args()

src = pathlib.Path(args.upstream).read_text(encoding="utf-8")
s = src
missing = []
mapping = json.loads((HERE / "zh-map.json").read_text(encoding="utf-8"))
wrapper_template = (HERE / "zh-wrapper-template.js").read_text(encoding="utf-8")
wrapper = wrapper_template.replace("__ZH_MAP__", json.dumps(mapping, ensure_ascii=False))

def tr(text):
    key = ' '.join(text.split()).strip()
    return mapping.get(key)
# command names
def replace_cmd(m):
    zh = tr(m.group(2))
    if not zh:
        missing.append('command: ' + m.group(2)); return m.group(0)
    return m.group(1) + zh + '"'
s, n = re.subn(r'(addCommand\(\{id:"[^"]+",name:")([^"]+)"', replace_cmd, s)
print('command names processed', n)
# Direct display-string replacements applied to the official bundle BEFORE wrapper injection
repl = [
    # ribbon tooltip and file context menus
    ('"git-pull-request","Open Git source control"', '"git-pull-request","打开 Git 源代码管理"'),
    ('"Git: Stage"', '"Git：暂存"'), ('"Git: Unstage"', '"Git：取消暂存"'), ('"Git: Add to .gitignore"', '"Git：添加到 .gitignore"'),
    ('"Open in default app"', '"用默认应用打开"'), ('"Show in system explorer"', '"在系统文件管理器中显示"'), ('"Copy commit hash"', '"复制提交哈希"'),
    ('i.setText("Edit .gitignore")', 'i.setText("编辑 .gitignore")'),
    # source control view labels
    ('aria-label="More commit actions"', 'aria-label="更多提交操作"'), ('aria-label="Stage all"', 'aria-label="全部暂存"'),
    ('aria-label="Unstage all"', 'aria-label="全部取消暂存"'), ('aria-label="Push"', 'aria-label="推送"'),
    ('aria-label="Pull"', 'aria-label="拉取"'), ('aria-label="Change Layout"', 'aria-label="切换布局"'),
    ('aria-label="Refresh"', 'aria-label="刷新"'), ('aria-label="Unstage"', 'aria-label="取消暂存"'),
    ('aria-label="Discard"', 'aria-label="丢弃"'), ('aria-label="Stage"', 'aria-label="暂存"'),
    ('aria-label="Open File"', 'aria-label="打开文件"'), ('placeholder="Commit Message"', 'placeholder="提交信息"'),
    ('>Staged Changes<', '>已暂存变更<'), ('>Changes<', '>变更<'), ('>Recently Pulled Files<', '>最近拉取的文件<'),
    ('ye(De,"aria-label","Clear")', 'ye(De,"aria-label","清除")'),
    ('"And "+(e.files.length-500)+" more files"', '"另有 "+(e.files.length-500)+" 个文件"'),
    # commit action tooltips in source control view
    ('let De=Z?" and sync":"";', 'let De=Z?"并同步":"";'),
    ('"Resolve conflicts before committing"', '"解决冲突后再提交"'),
    ('"Commit all changes and sync"', '"提交全部变更并同步"'),
    ('`Commit ${F(C)} staged ${F(C)===1?"file":"files"}${De}`', '`提交 ${F(C)} 个已暂存文件${De}`'),
    ('`Stage and commit all ${F(x)} changed ${F(x)===1?"file":"files"}${De}`', '`暂存并提交全部 ${F(x)} 个变更文件${De}`'),
    ('"Nothing staged \\u2014 stage changes before committing"', '"没有已暂存内容，请先暂存变更再提交"'),
    ('Z?"Sync (no changes to commit)":"No changes to commit"', 'Z?"同步（没有需要提交的变更）":"没有需要提交的变更"'),
    ('.setTitle("Commit staged")', '.setTitle("提交已暂存变更")'), ('.setTitle("Stage all and commit")', '.setTitle("全部暂存并提交")'),
    ('.setTitle("Amend staged")', '.setTitle("修订已暂存提交")'), ('.setTitle("Commit staged and sync")', '.setTitle("提交已暂存变更并同步")'),
    # status bar
    ('`${r?"Offline: ":""}Last Commit: ${n}`', '`${r?"离线：":""}最近提交：${n}`'),
    ('`\n(${this.unPushedCommits} unpushed commits)`', '`\n（${this.unPushedCommits} 个未推送提交）`'),
    ('r?"Git is offline":"Git is ready"', 'r?"Git 已离线":"Git 就绪"'),
    # settings: raw description fragments and debug area
    ('text:` Specify custom date format. E.g. "${fv}. See `', 'text:` 自定义日期格式，例如 "${fv}。请参阅 `'),
    ('text:"Moment.js documentation"', 'text:"Moment.js 文档"'),
    ('text:" for more formats."', 'text:" 查看更多格式。"'),
    ('text:"Feature guide and quick examples"', 'text:"功能指南与快速示例"'),
    ('text:" The commit hash, author name and authoring date can all be individually toggled."', 'text:" 提交哈希、作者名称和创作日期均可单独切换显示。"'),
    ('text:"Hide everything, to only show the age-colored sidebar."', 'text:"隐藏全部信息，只显示按时间着色的侧边栏。"'),
    ('text:"With "', 'text:"选择 "'), ('text:"same commit"', 'text:"同一提交"'), ('text:"all commits"', 'text:"所有提交"'),
    ('text:", cut-copy-paste-ing of text is followed within the same commit and the original commit of authoring will be shown."', 'text:"，同一提交内的剪切复制粘贴会被跟踪，并显示原始创作提交。"'),
    ('text:", cut-copy-paste-ing text inbetween multiple commits will be detected."', 'text:"，跨多个提交的剪切复制粘贴也会被识别。"'),
    ('text:"It uses "', 'text:"它使用 "'),
    ('text:` and for matches (at least ${Hd} characters) within the same (or all) commit(s), `', 'text:`；当同一（或所有）提交内存在至少 ${Hd} 个字符的匹配时，`'),
    ('text:"the originating"', 'text:"原始"'),
    ("text:\" commit's information is shown.\"", 'text:"提交的信息。"'),
    ('text:"The CSS color of the gutter text."', 'text:"行号栏文字的颜色。"'),
    ('text:"It is highly recommended to use "', 'text:"强烈建议使用 "'),
    ('text:"CSS variables"', 'text:"CSS 变量"'),
    ('text:" defined by themes (e.g. "', 'text:" 由主题定义（例如 "'),
    ('text:" or "', 'text:" 或 "'),
    ('text:"), because they automatically adapt to theme changes."', 'text:"），因为它们会自动适配主题变化。"'),
    ('text:"See: "', 'text:"参见："'),
    ('text:"List of available CSS variables in Obsidian"', 'text:"Obsidian 可用的 CSS 变量列表"'),
    ('text:"Format string"', 'text:"格式字符串"'),
    ('text:" to display the authoring date."', 'text:" 用于显示创作日期。"'),
    ('text:`Currently: ${n}`', 'text:`当前：${n}`'),
    ('text:"Supports \'rgb(r,g,b)\', \'hsl(h,s,l)\', hex (#) and named colors (e.g. \'black\', \'purple\'). Color preview: "', 'text:"支持 \'rgb(r,g,b)\'、\'hsl(h,s,l)\'、十六进制（#）和颜色名称（例如 \'black\'、\'purple\'）。颜色预览："'),
    ('text:"Whitespace and newlines are interpreted as part of the document and in changes by default (hence not ignored). This makes the last line being shown as \'changed\' when a new subsequent line is added, even if the previously last line\'s text is the same."',
     'text:"默认情况下，空格和换行被视为文档和变更的一部分（即不忽略）。因此，在末尾新增一行时，即使原来的最后一行内容没变，也会显示为“已更改”。"'),
    ('text:"If you don\'t care about purely-whitespace changes (e.g. list nesting / quote indentation changes), then activating this will provide more meaningful change detection."',
     'text:"如果你不关心纯空白变更（例如列表层级、引用缩进变化），开启此项可获得更有意义的变更检测。"'),
    ('`${n.asDays()} days`', '`${n.asDays()} 天`'),
    ('"invalid!"', '"无效！"'),
    ('let n=r==="oldest"?`oldest (${this.settings.lineAuthor.coloringMaxAge} or older)`:"newest";i.nameEl.setText(`Color for ${n} commits`)',
     'let n=r==="oldest"?`最旧（${this.settings.lineAuthor.coloringMaxAge} 或更早）`:"最新";i.nameEl.setText(`${n}提交的颜色`)'),
    ('l.setText("Copy Debug Information")', 'l.setText("复制调试信息")'),
    ('new U.Notice("Debug information copied to clipboard. May contain sensitive information!")', 'new U.Notice("调试信息已复制到剪贴板，其中可能包含敏感信息！")'),
    ('alt:"Buy Me a Coffee at ko-fi.com"', 'alt:"在 ko-fi.com 请作者喝杯咖啡"'),
    ('"invalid color"', '"无效颜色"'),
    # raw template-literal fragments containing literal newlines
    ('The time-zone in which the authoring date should be shown.', '显示创作日期所使用的时区。'),
    ('Either your local time-zone (default),', '可选择你的本地时区（默认）、'),
    ("the author's time-zone during commit creation or", '提交创建时作者所在的时区，或'),
    ('The oldest age in the line author coloring. Everything older will have the same color.', '创作日期着色中最旧的年龄。更早的提交都使用同一种颜色。'),
    ('Smallest valid age is "1d". Currently: ${s}', '最小有效值为 "1d"。当前：${s}'),
    ('Debugging and logging:', '调试与日志：'),
    ('You can always see the logs of this and every other plugin by opening the console with', '打开下方控制台即可查看本插件及其他所有插件的日志：'),
]
for old, new in repl:
    c = s.count(old)
    if c == 0:
        missing.append('direct: ' + old[:120])
    s = s.replace(old, new)
# view/tab titles and diff labels
for old, new in [
    ('name:"Source Control"', 'name:"源代码管理"'),
    ('name:"History"', 'name:"历史"'),
    ('name:"Diff view"', 'name:"差异视图"'),
    ('name:"Diff View"', 'name:"差异视图"'),
    ('`Diff: ${i} ${n}`', '`差异：${i} ${n}`'),
    ('`Diff: ${i}`', '`差异：${i}`'),
    ('" (Working Tree)"', '"（工作区）"'),
    ('" (Index)"', '"（暂存区）"'),
]:
    c = s.count(old)
    if c == 0:
        missing.append('view title: ' + old)
    s = s.replace(old, new)

# ---- notification and dialog strings ----
static_quoted = [
    "No repository found", "Too many changes to display", "Automatic routines are currently paused.",
    "Initialized new repo", "Aborted clone", "Invalid depth. Aborting clone.", "Cloned new repo.",
    "Please restart Obsidian", "Pull: Everything is up-to-date", "No commits to push",
    "Commit aborted: No commit message provided", "No changes to commit", "Cannot push. You have conflicts",
    "Pushed to remote", "Fetched from remote", "No upstream branch is set. Please select one.",
    "Aborted. No upstream-branch is set!", "Fetching remote branches", "Aborted",
    "Discarded all changes in tracked files.", "Discarded all files.", "Paused automatic routines.",
    "Resumed automatic routines.", "Successfully deleted repository. Reloading plugin...",
    "Auto backup: Please enter a custom commit message. Leave empty to abort",
    "Nothing staged. Stage changes first or use Commit all changes.",
    "Stdout from commit message script is empty. Using default message.",
    "This takes longer: Getting status", "No current branch found. Cannot pull.", "No current branch found. Cannot push.",
    "Git: Going into offline mode. Future network errors will no longer be displayed.",
    "It seems like you are not using GitHub",
    "Can't find a valid git repository. Please create one via the given command or clone an existing repo.",
    "ObsidianGit: Base path does not exist",
    # dialog placeholders
    "Create new branch", "Delete branch", "Select branch to checkout",
    "Not supported files will be opened by default app!",
    "Type your message and select optional the version with the added date.", "Enter remote URL",
    "Select a remote", "Specify your username", "Specify your password/personal access token",
]
for en in static_quoted:
    zh = tr(en)
    old = '"' + en + '"'
    c = s.count(old)
    if not zh:
        missing.append('translation: ' + en); continue
    if c == 0:
        missing.append('static: ' + en)
    s = s.replace(old, '"' + zh + '"')
dynamic = [
    ('Cloning new repo into "${s}"', '正在将新仓库克隆到 "${s}"'),
    ('`You have conflicts in ${i.conflicted.length} ${i.conflicted.length==1?"file":"files"}`', '`有 ${i.conflicted.length} 个文件存在冲突`'),
    ('`Did not commit, because you have conflicts in ${l.conflicted.length} ${l.conflicted.length==1?"file":"files"}. Please resolve them and commit per command.`', '`未提交：有 ${l.conflicted.length} 个文件存在冲突。请先解决冲突，再按命令提交。`'),
    ('"Did not commit, because you have conflicts. Please resolve them and commit per command."', '"未提交：存在冲突。请先解决冲突，再按命令提交。"'),
    ('`Cannot push. You have conflicts in ${i.conflicted.length} ${i.conflicted.length==1?"file":"files"}`', '`无法推送：有 ${i.conflicted.length} 个文件存在冲突`'),
    ('`Committed${v?" approx.":""} ${g} ${g==1?"file":"files"}`', '`已提交${v?"约 ":""} ${g} 个文件`'),
    ('`Pushed ${n} ${n==1?"file":"files"} to remote`', '`已推送 ${n} 个文件到远程`'),
    ('`Pulled ${r.length} ${r.length==1?"file":"files"} from remote`', '`已从远程拉取 ${r.length} 个文件`'),
    ('`Switched to ${', '`已切换到 ${'),
    ('`Created new branch ${', '`已创建新分支 ${'),
    ('`Deleted branch ${', '`已删除分支 ${'),
    ('`Set upstream branch to ${', '`已将上游分支设置为 ${'),
    ('`Running \'${i}\'...`', '`正在运行 \'${i}\'...`'),
    ('Aborted commit, because the following files are too big:', '已取消提交，因为以下文件过大：'),
    ('Please remove them or add to .gitignore.', '请移除这些文件或将它们添加到 .gitignore。'),
]
for old, new in dynamic:
    c = s.count(old)
    if c == 0:
        missing.append('dynamic: ' + old[:120])
    s = s.replace(old, new)

if missing:
    print("Patch did not match the supplied upstream bundle:", file=sys.stderr)
    for item in missing:
        print("  - " + item, file=sys.stderr)
    raise SystemExit(1)

# Inject runtime localization last, after all direct string replacements.
anchor = '"use strict";'
if anchor not in s:
    raise SystemExit('use strict anchor missing')
if '__obsidianGitZhInstalled' in s:
    raise SystemExit('bundle is already patched')

s = s.replace(anchor, anchor + '\n' + wrapper, 1)
pathlib.Path(args.output).write_text(s, encoding='utf-8')
print(f'Patched {len(src.encode())} bytes -> {len(s.encode())} bytes: {args.output}')
