(function () {
    try {
        const O = require("obsidian");
        if (window.__obsidianGitZhInstalled) return;
        const tr = __ZH_MAP__;
        const act = { "commit-and-sync": "提交并同步", commit: "提交", push: "推送", pull: "拉取" };
        function t(value) {
            if (typeof value !== "string") return value;
            const key = value.replace(/\s+/g, " ").trim();
            if (Object.prototype.hasOwnProperty.call(tr, key)) return tr[key];
            let m;
            m = key.match(/^Auto (commit-and-sync|commit|push|pull) interval \(minutes\)$/);
            if (m) return "自动" + act[m[1]] + "间隔（分钟）";
            m = key.match(/^Auto (commit-and-sync|commit|push|pull) after stopping file edits$/);
            if (m) return "停止编辑文件后自动" + act[m[1]];
            m = key.match(/^Auto (commit-and-sync|commit) after latest commit$/);
            if (m) return "最近一次提交后自动" + act[m[1]];
            m = key.match(/^Auto (commit-and-sync|commit) only staged files$/);
            if (m) return "仅对已暂存文件自动" + act[m[1]];
            m = key.match(/^Specify custom commit message on auto (commit-and-sync|commit)$/);
            if (m) return "自动" + act[m[1]] + "时指定提交信息";
            m = key.match(/^Commit message on auto (commit-and-sync|commit)$/);
            if (m) return "自动" + act[m[1]] + "时的提交信息";
            m = key.match(/^(Commit and sync|Commit) changes every X minutes\. Set to 0 \(default\) to disable\. \(See below setting for further configuration!\)$/);
            if (m) return "每 X 分钟自动" + (m[1] === "Commit and sync" ? "提交并同步" : "提交") + "一次。设为 0（默认）可禁用。（更多配置见下方设置！）";
            m = key.match(/^Requires the (commit-and-sync|commit) interval not to be 0\. If turned on, do auto (commit-and-sync|commit) every (\d+) minutes? after stopping file edits\. This also prevents auto (commit-and-sync|commit) while editing a file\. If turned off, it's independent from the last file edit\.$/);
            if (m) return "需要先开启自动" + act[m[2]] + "，且对应间隔不为 0。开启后，停止编辑文件 " + m[3] + " 分钟后自动" + act[m[2]] + "；编辑文件期间也不会自动" + act[m[2]] + "。关闭时则不受最后一次编辑时间限制。";
            m = key.match(/^If turned on, sets last auto (commit-and-sync|commit) timestamp to the latest commit timestamp\. This reduces the frequency of auto (commit-and-sync|commit) when doing manual commits\.$/);
            if (m) return "开启后，将上次自动" + act[m[1]] + "的时间设为最近一次提交的时间，从而减少手动提交后自动" + act[m[2]] + "的频率。";
            m = key.match(/^If turned on, only staged files are committed on (commit-and-sync|commit)\. If turned off, all changed files are committed\.$/);
            if (m) return "开启后，自动" + act[m[1]] + "时只提交已暂存文件；关闭后，会提交所有变更文件。";
            m = key.match(/^Most of the time you want to push after committing\. Turning this off turns a commit-and-sync action into commit (and pull )?only\. It will still be called commit-and-sync\.$/);
            if (m) return "通常提交后都需要推送。关闭此项后，“提交并同步”将只执行提交" + (m[1] ? "并拉取" : "") + "，但名称仍为“提交并同步”。";
            m = key.match(/^On commit-and-sync, pull commits as well\. Turning this off turns a commit-and-sync action into commit (and push )?only\.$/);
            if (m) return "“提交并同步”时会同时拉取提交。关闭此项后，将只执行提交" + (m[1] ? "并推送" : "") + "。";
            m = key.match(/^Set to default: "(.*)"$/);
            if (m) return "恢复默认值：“" + m[1] + "”";
            return value;
        }
        const wrap = (proto, method, transform) => {
            if (!proto || typeof proto[method] !== "function") return;
            const orig = proto[method];
            if (orig.__zhOriginal) return;
            const wrapped = function (...args) {
                if (args.length > 0 && typeof args[0] === "string") args[0] = transform(args[0]);
                return orig.apply(this, args);
            };
            wrapped.__zhOriginal = orig;
            proto[method] = wrapped;
        };
        wrap(O.Setting && O.Setting.prototype, "setName", t);
        wrap(O.Setting && O.Setting.prototype, "setDesc", t);
        wrap(O.Setting && O.Setting.prototype, "setTooltip", t);
        wrap(O.TextComponent && O.TextComponent.prototype, "setPlaceholder", t);
        if (O.TextAreaComponent && (!O.TextComponent || O.TextAreaComponent.prototype.setPlaceholder !== O.TextComponent.prototype.setPlaceholder)) wrap(O.TextAreaComponent.prototype, "setPlaceholder", t);
        wrap(O.ButtonComponent && O.ButtonComponent.prototype, "setButtonText", t);
        wrap(O.ButtonComponent && O.ButtonComponent.prototype, "setTooltip", t);
        wrap(O.ExtraButtonComponent && O.ExtraButtonComponent.prototype, "setTooltip", t);
        const ddProto = O.DropdownComponent && O.DropdownComponent.prototype;
        if (ddProto && typeof ddProto.addOptions === "function" && !ddProto.addOptions.__zhOriginal) {
            const orig = ddProto.addOptions;
            const wrapped = function (options) {
                if (options && typeof options === "object") {
                    const translated = {};
                    for (const k of Object.keys(options)) translated[k] = typeof options[k] === "string" ? t(options[k]) : options[k];
                    options = translated;
                }
                return orig.call(this, options);
            };
            wrapped.__zhOriginal = orig;
            ddProto.addOptions = wrapped;
        }
        if (ddProto && typeof ddProto.addOption === "function" && !ddProto.addOption.__zhOriginal) {
            const orig = ddProto.addOption;
            const wrapped = function (value, display) {
                if (typeof display === "string") display = t(display);
                return orig.call(this, value, display);
            };
            wrapped.__zhOriginal = orig;
            ddProto.addOption = wrapped;
        }
        window.__obsidianGitZhInstalled = true;
    } catch (e) {
        console.error("Obsidian Git 中文补丁加载失败", e);
    }
})();
