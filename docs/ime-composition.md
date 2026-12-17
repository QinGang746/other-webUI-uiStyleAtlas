# IME 安全的 Enter 快捷键

自定义的 Enter 发送或 Enter 搜索处理程序必须区分 IME 确认与提交。韩语、日语和中文输入法在组合文本时可能会使用 Enter；此时发送可能会把尚未完成的文本发布出去。本指南涵盖 Web 键盘处理程序，而非新的原生输入实现。

## 纯 DOM 示例

在一个带标签的 textarea 上使用此快捷键，并配一个独立的提交按钮。保留 Shift+Enter 用于换行。此示例只处理未加修饰键的 Enter；Ctrl、Meta 和 Alt 快捷键仍属于应用各自独立的策略。请通过表单路由提交，以便原生校验和提交处理程序仍会执行。

```html
<form id="message-form">
  <label for="message">Message</label>
  <textarea id="message" name="message" required></textarea>
  <button type="submit">Send</button>
</form>
```

```js
const textarea = document.querySelector('#message');
const form = document.querySelector('#message-form');

textarea.addEventListener('keydown', e => {
  if (e.key !== 'Enter' || e.shiftKey || e.ctrlKey || e.metaKey || e.altKey) return;
  // Suppress newline/implicit submit before deciding whether to send.
  e.preventDefault();
  if (e.isComposing || e.keyCode === 229) return;
  if (!e.repeat) form.requestSubmit();
});
```

`isComposing` 是首要检查项。已废弃的 `keyCode === 229` 检查是一个范围很窄的兼容性回退方案，用于受影响的浏览器中由 IME 处理的按键，包括在 compositionend 之后才投递确认键 keydown 的 Safari 配置。它不能替代对 `event.key` 的使用，也不构成通用的键盘 API 推荐。一个 WebKit 事件顺序修复随后被回退（见 issue 311717 和 317127）。不要假定该问题仅限于较旧的 Safari 版本，也不要仅凭 issue 165004 的已解决状态就移除该回退。请验证你所支持的具体已发布浏览器/操作系统/输入法组合。

被处理的 Enter 路径会在检查组合状态之前取消其默认行为，遵循 Chrome 的指南，因此从 229 路径返回时不会留下换行或隐式表单提交。实际的 IME 确认行为仍需执行下文的手动检查。

在 React 中，请在 `onKeyDown` 处理程序中从 `event.nativeEvent` 读取 `isComposing`。仅靠 compositionstart/compositionend 标志无法覆盖上文所述的 Safari 顺序问题。不要在 compositionend 中提交：完成文本组合并不代表同意发送。

`keyCode` 回退值也可以从该原生事件读取；React 也会在其键盘事件上暴露 keyCode。本指南的可执行示例是纯 DOM，而非已挂载的 React 组件。

虚拟键盘可能会报告 `Unidentified` 或 `Process`，而不是 `Enter`。不要把每个 229 事件都解释为提交请求。请保持显式的 Send 按钮可用，以便移动端用户在没有硬件键盘快捷键的情况下也能提交。

表单内普通的单行 input 在没有自定义 Enter 处理程序时应保留原生表单提交行为。不要将此处理程序添加到每个 input 上。对于自定义的单行搜索快捷键，请调整换行策略并应用同样的 IME 防护。

本示例需要 `HTMLFormElement.requestSubmit()` 支持。如果你的目标浏览器不支持，请保留原生表单提交，或使用单独测试过的提交按钮路径；不要假定此示例支持所有旧版 Safari 版本。

## 验证

自动化示例检查会同时执行 CSV 和本文档中的 JavaScript 示例。它们覆盖的是处理程序分支，而非操作系统 IME。在声称兼容浏览器/IME 之前，请手动检查所支持的浏览器、操作系统和输入法组合，并记录其版本：

1. 组合韩语文本（如 `한글`），并在组合处于活动状态时按 Enter。用于确认组合的按键不得发送、搜索或清空输入框。
2. 组合结束后，再单独按一次 Enter。应只提交一次；按住它不得导致重复提交。检查预期的修饰键策略。
3. 分别检查日语转换和中文候选词确认；仅测试韩语无法证明支持每一种 CJK 输入法。
4. 保持 Shift+Enter 换行、正常输入、粘贴以及显式 Send 按钮可用。确认必填输入框为空时仍无法通过原生校验。
5. 在受影响的 Safari 版本上，检查 isComposing 为 false 且 keyCode 为 229 的 IME 确认 keydown；它不得激活自定义快捷键。
6. 在受支持的移动端键盘上，确认即使键盘不发出可识别的 Enter keydown，可见的 Send 按钮也能正常工作。

## 参考文献

- [W3C UI Events: key events during composition](https://www.w3.org/TR/uievents/#events-composition-key-events)
- [Chrome for Developers: IME-safe enter-to-submit](https://developer.chrome.com/docs/modern-web-guidance/guides/forms/ime-safe-enter-submit)
- [WebKit issue 165004: original event-ordering report](https://bugs.webkit.org/show_bug.cgi?id=165004)
- [WebKit issue 311717: fix and later reversion discussion](https://bugs.webkit.org/show_bug.cgi?id=311717)
- [WebKit issue 317127: disabling the changed event ordering](https://bugs.webkit.org/show_bug.cgi?id=317127)
