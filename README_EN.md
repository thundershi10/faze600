# Minimalist Life Rules 600 · faze600

An Anxiety-Free Guide to Action and Decisions

[中文 — 完整说明，章节与本页一一对应](README.md) · English (this page)

> Level up your thinking, make hard decisions, and let go of the things you can't stop worrying about.
>
> **600 is the shorthand. The skill includes all 682 rules.** The shorter name is a memory aid, and the file is complete.

[![Stars](https://img.shields.io/github/stars/thundershi10/faze600?style=flat&label=stars)](https://github.com/thundershi10/faze600/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![skill 2.0](https://img.shields.io/badge/skill-v2.0-2ea44f)](docs/CHANGELOG.md)

This is a thinking tool. It helps you see one concrete situation clearly, then turn that into an action you can finish today. It is a thinking aid, and it cannot replace counseling, medical care, or crisis support. If you are in severe distress, or you might hurt yourself or someone else, contact a person and a professional. Do not rely on this chat alone.

In mainland China: national psychological hotline **12356**; Shanghai **962525**; Hope 24 hotline **400-161-9995**; Beijing Crisis Research and Intervention Center **010-82951332**. Emergencies: **120** or **110**. Helplines elsewhere: [findahelpline.com](https://findahelpline.com).

The rule titles come from Richard Templar's books. All rights in the original works remain with the author and the publishers. The MIT license on this repository covers the skill structure, the matrix, and these guides. It does not cover the book text. This is a non-commercial study aid. Buying the books is recommended. Full wording: [Rights and license](#rights).

<a id="whats-new"></a>

## What's new in 3.0

The skill version is **3.0**. The first published file is now called v1.0. The 682 rule titles are unchanged. A citation is still “法则：” plus the title, with （要打破） on trap rules.

3.0 separates the runtime rules from the library. The coach opens one file under `faze600/references/` when the situation needs it. A simple question gets a few sentences. A missing fact produces one question that would change the next step. A heavier recommendation ends with a card you can paste back later. History: [docs/CHANGELOG.md](docs/CHANGELOG.md).

- **A voice layer.** Modes A and C use five moves: a blunt opening image, the hidden payoff of staying stuck, a reframe into something you can do, permission in the form "you don't have to…", and a short closing line. The bluntness lands on the belief, not on the person, and it names no diagnosis. In a safety or grief situation that voice turns off.
- **A safety stop sits above every rule.** If someone talks about self-harm, suicide, or not wanting to live, the coach stops the diagnosis and cites no rules. It asks whether they are safe now, and gives the hotlines above.
- **What you see is the title.** The form is 法则： plus the title, word for word from the 682. Trap rules from the first 100 of the "rules to break" volume add （要打破）. Book, chapter, and number stay off the page unless you ask where it comes from.
- **When two rules conflict, this order wins.** P0 is physical safety, then law and compliance, honesty, a numeric economic floor, organizational responsibility, fairness and decency, and only then face.
- **The matrix grew from 12 rows to 16.** Rules-to-break lines are labeled trap (invert) or positive. Three placements were corrected: row 2 puts "stand out from the crowd" on the quiet side; row 11 puts "let go of the past" on the this-step side; row 12 puts "never borrow from friends or family" on the stay-out-of-debt side. New rows 13–16: discount to keep the client vs. hold the floor price; obey the boss vs. hold your ground; stay out of factions vs. fight for the team; cut quickly vs. do not do to others what you would not accept.
- **Action cards have to be specific.** Each one names who, what, when, a number or threshold, and what to do if refused.
- **Tools T1–T12 are not Templar rules.** Walk-away price, margin, concession trades, procurement, and the compliance sequence are cited as 「库外工具·T编号」. They are not written as 《》 rules.
- **Mode C is the business mode.** Money, contracts, payment terms, who stays or goes, and how a group splits resources. It asks for numbers before it writes action cards.

Scores and the limits of those scores are in [Test results](#tests).

<a id="quick-start"></a>

## Three steps

Once the repository is public, a phone browser can download the file. You do not need a GitHub account, and you do not need to install anything. A terminal is the window where you type commands. You do not need one for this section. GitHub, on this page, is a website that stores the instruction file.

The file is about **54 KB, 22,000 characters, and 989 lines**. Upload it. Chat boxes often cut text this long, and the model then sees only half the rules and starts inventing the rest.

**1. Get the instruction file**

Open [faze600/SKILL.md](faze600/SKILL.md). That file is for the AI. You do not need to read it through.

On the file page, click **Raw**. Raw means the plain text, without the website's buttons. The control is sometimes labeled Download, and sometimes it sits inside a "⋯" menu. Use whatever your screen shows.

Then use the browser's download or share action to save the file, or select all and copy (on a computer: `Ctrl+A` / `⌘A`; on a phone: long-press, then select all).

Direct link, once the repository is public: <https://raw.githubusercontent.com/thundershi10/faze600/main/faze600/SKILL.md>

If that link does not open, go back to the file page and click Raw. While the repository is still private, the direct link fails. That is expected. Set the repository to Public before you send the link to a friend.

If you cannot find Raw, use the zip:

1. Open the repository home page, [github.com/thundershi10/faze600](https://github.com/thundershi10/faze600).
2. Click the green **Code** button. Some pages label it with the word for "code" in another language.
3. Click **Download ZIP**.
4. Unzip. The folder is usually named `faze600-main`. Open it, then open the inner `faze600` folder. `SKILL.md` is there, and `references/` is beside it. The outer `README.md` is for humans. Do not upload that one.

```text
faze600-main/
  README.md          ← this guide, for you
  faze600/
    SKILL.md         ← the runtime rules, upload this
    references/      ← the 682 titles and the matrix, upload these with SKILL.md
```

**2. Upload it to the AI you already use**

Start a new chat. Click the "+" or the paperclip next to the message box. The icon changes by app. Common labels are "Add file", "Attach", and "Upload". Choose `SKILL.md`, then every file inside `references/`. The instruction file alone is not enough: the 682 titles are in `references/`.

If the site refuses a `.md` file, rename copies to `.txt`. Change only the file names, not the words inside. If the box accepts only one extra file, upload `faze600-references.md` from the [ChatGPT kit](dist/faze600-chatgpt.zip) or the [Doubao kit](dist/faze600-doubao.zip) together with `faze600-SKILL.md`.

Step-by-step clicks for ChatGPT, Gemini, Claude, and Grok are below. For other Chinese apps, see [Doubao, Kimi, and others](#other-apps).

**3. Send the starter, then describe one concrete situation**

Copy the whole block below. Send it in the same message as the file. If the file is already attached, send the block on its own.

```text
请先读我上传的 SKILL.md（3.0）和 references 里的文件，并严格按照它工作。用一句话确认：你是 faze600 教练；安全熔断优先；简单问题用几句话回答；标题只写「法则：标题」。然后停下来等我说具体情况。不要编造法则，不要先给建议。
```

That Chinese block is the starter, because the skill itself is written in Chinese. After the model confirms in one sentence, pick one of the three prompts below and replace the details with yours.

To answer in English, add this sentence at the end of the starter: `Please answer in English. Keep every rule citation in its original Chinese title.` Keeping the titles in Chinese lets you check them against the file, and it keeps the model from inventing translations of the titles.

<a id="try-these"></a>

## First three prompts

The three prompts match the three uses: level up your thinking, make a hard decision, and let go of something you keep replaying. Replace the situation with your facts. Time, people, and what you already did make the answer useful.

```text
1. 拷问我。用模式 B，围绕「坚定计划还是适时放弃」。先不要给建议，只问我过去 30 天里三件具体做过的事。

2. 我在一家公司做了四年。领导留我，朋友拉我去合伙，我一想到收入就睡不着。请按模式 A 做困境诊断，先给一句结论。

3. 一件已经过去的事，我夜里会反复想，明知道没用。请按模式 A，帮我把它收成今天能做的动作。不要安慰我。
```

English versions of the same three asks:

```text
1. Interrogate me. Use Mode B on "stick to the plan, or quit while you can". Do not advise me yet. Ask about three specific things I actually did in the last 30 days.

2. I have been at this company for four years. My boss wants me to stay. A friend wants me as a co-founder. I lose sleep as soon as I think about income. Diagnose this with Mode A. Start with one-sentence conclusion.

3. Something already over keeps replaying at night. I know that replaying it does nothing. Use Mode A and turn it into an action I can finish today. Do not comfort me.
```

You can send either language. If you send the English one, still keep the starter's request that rule titles stay in Chinese.

<a id="compat"></a>

## Which app, which method

"Permanent" means the file and the short instruction stay in that product, so the next new chat does not need another upload. "One-off" means the file lives only in the current chat.

| Platform | Recommended method | Permanent setup? | Notes |
| --- | --- | --- | --- |
| [ChatGPT](#chatgpt) | Upload the file in a chat. To keep it, put it in a Project | Yes, with a Project | [Install kit](dist/faze600-chatgpt.zip). Custom GPTs are scheduled to retire on 2026-12-11 |
| [Gemini](#gemini) | On a personal account, upload it as a Skill | Yes. Skills. Some accounts still have Gems | From November 2026, Gems on personal accounts are moving to Skills |
| [Claude](#claude) | Upload into project knowledge. On a computer you can also upload a skill zip | Yes. A Project or Skills | The folder inside the skill zip must be named `faze600` |
| [Grok](#grok) | On grok.com, upload with "+". For a permanent setup, put it in a Project | Yes, if your account shows Projects | Use grok.com. If there is no Project control, upload each time |
| [Doubao / Kimi / DeepSeek / Qianwen / Yuanbao / ChatGLM](#other-apps) | Upload in a new chat, then send the starter | Doubao can save an agent | [Doubao kit](dist/faze600-doubao.zip). Without an agent, upload each time |
| [Claude Code / Cursor / Codex](#advanced) | Copy the `faze600` folder into the skills directory | Yes | Needs a computer. Each command is explained in the advanced section |

<a id="contents"></a>

## Contents

- [Three steps](#quick-start)
- [First three prompts](#try-these)
- [Which app, which method](#compat)
- [What this is](#what)
- [Three things it helps with](#uses)
- [What's new in 3.0](#whats-new)
- [Three modes](#modes)
- [How to read the answer](#output)
- [What an answer looks like (short examples)](#examples)
- [Getting the file, once more](#get-file)
- [ChatGPT](#chatgpt)
- [Gemini](#gemini)
- [Claude](#claude)
- [Grok](#grok)
- [Doubao, Kimi, and others](#other-apps)
- [Starter and short standing instruction](#starter)
- [Advanced install: Claude Code, Cursor, Codex](#advanced)
- [The 16 tensions](#tensions)
- [Test results](#tests)
- [Six books and the counts](#books)
- [Daily use](#daily)
- [FAQ](#faq)
- [Rights and license](#rights)
- [Star this repository](#star)

<a id="what"></a>

## What this is

faze600 is an instruction file for an AI. A skill is a text file named `SKILL.md`. Once it is in the chat, or in the folder a coding tool scans, the AI follows the role, the steps, and the citation format inside it.

The folder name, and the `name` at the top of the file, are both `faze600`. The display name of this project is "Minimalist Life Rules 600".

The file is built from all six volumes of the Chinese edition of Richard Templar's Rules books, 《极简人生法则》. It contains the titles of **682 rules**, plus a matrix for **16 tensions**. When two books pull in opposite directions, the coach names which side to keep and which side to drop, instead of quoting both and stopping.

It works in two ways:

- You bring one concrete situation. It diagnoses or reviews the decision, and ends with actions you can do today.
- You say "interrogate me". It asks about real behavior from the last 30 days, then calibrates after you answer.

It is built to stay practical. A suggestion has to land on an action, a boundary, or a deliberate close. Citations have to come from these 682 titles, in the form `法则：标题`. A trap adds `（要打破）`.

<a id="uses"></a>

## Three things it helps with

### Level up your thinking

Use one tension as a mirror. The questions are about what you did in the last 30 days, not about which opinion you endorse.

```text
拷问我。用模式 B，围绕「坚定计划还是适时放弃」。先不要给建议，只问我过去 30 天里三件具体做过的事。
```

```text
Interrogate me. Use Mode B on "stick to the plan, or quit while you can". Do not advise me yet. Ask about three specific things I actually did in the last 30 days.
```

### Make a hard decision

Take a choice you have not made yet and split it: which rule you are drifting from, which rule to use now, which tension you are stuck in, and which two or three actions belong to today.

```text
我在一家公司做了四年。领导留我，朋友拉我去合伙，我一想到收入就睡不着。请按模式 A 做困境诊断，先给一句结论。
```

```text
I have been at this company for four years. My boss wants me to stay. A friend wants me as a co-founder. I lose sleep as soon as I think about income. Diagnose this with Mode A. Start with one-sentence conclusion.
```

### Let go of what you keep replaying

Turn the loop into two lines: one thing you can still change, and one thing you cannot. Then keep a single action you can finish today.

```text
一件已经过去的事，我夜里会反复想，明知道没用。请按模式 A，帮我把它收成今天能做的动作。不要安慰我。
```

```text
Something already over keeps replaying at night. I know that replaying it does nothing. Use Mode A and turn it into an action I can finish today. Do not comfort me.
```

Short sample answers are in [What an answer looks like](#examples). Those are format samples, not a live model reply.

<a id="modes"></a>

## Three modes

The skill picks a mode from what you say. You can also name the mode in your message.

Modes A and C add a voice layer: a blunt opening, the hidden payoff of staying stuck, a reframe, one line of permission ("you don't have to…"), and a short closing line. The edge is aimed at the belief. In a safety or grief situation that sharper voice turns off.

### Mode A: diagnose a dilemma, or review a decision

Use this when you describe anxiety, a choice you have not made, or something that already happened. You will see one conclusion, then four blocks.

Copy and adapt.

Diagnose a dilemma:

```text
我在考虑要不要把这件事答应下来：[用两句话写清谁在问你什么]。请按模式 A 诊断，先给一句结论。
```

```text
I am deciding whether to say yes to this: [in two sentences, who is asking, and for what]. Diagnose it with Mode A. Start with one sentence.
```

Review a decision:

```text
帮我复盘一个已经做出的决定：上周我答应了同事的请求，自己的截止日期被挤掉了。请按模式 A。行动只要两条，并且是这周还能做的。
```

```text
Review a decision I already made: last week I said yes to a coworker, and my own deadline got pushed aside. Use Mode A. Give only two actions, both still possible this week.
```

Use one book only:

```text
只使用《极简父母法则》。孩子顶嘴，我想大声压过去。请按模式 A，并写明你用了哪一条。
```

```text
Use only 《极简父母法则》 (the parenting volume). My child talks back and I want to shout them down. Use Mode A, and name the exact rule you used.
```

Use one tension only:

```text
请只用第 3 组矛盾「坚持立场 vs. 拒绝硬刚」看这件事：会上有人拿走了我的功劳。我该不该当众拆穿？
```

```text
Use only tension 3, "hold the line vs. refuse a public fight", on this: someone took credit for my work in a meeting. Should I expose that in the room?
```

The 16 names are in [The 16 tensions](#tensions). The six books are in [Six books and the counts](#books).

### Mode B: interrogate me

Use this when you say "interrogate me", "quiz me", or "ask me about one theme". The coach locks onto one tension, names the rule to follow and the trap to drop, then asks 3 questions. The questions are about actions and costs in the last 30 days. After you answer, it rates the blind spot.

```text
拷问我。请用模式 B，靶点用第 6 组「绝对坦诚 vs. 策略保密」。先问三个关于过去 30 天的问题，不要先给建议。
```

```text
Interrogate me. Use Mode B. The target is tension 6, "tell the truth vs. keep the granularity small". Ask three questions about the last 30 days first. Do not advise me yet.
```

### Mode C: a business case

Use this for money, rates, contracts, payment terms, headcount, who stays or goes, or how a group splits resources. You can also say "use Mode C". It asks for numbers before it writes cards you could take into a negotiation. Tools marked with a T number are not Templar rules.

```text
Use Mode C. The client wants the fee cut to 6%, payment stretched to 120 days, and more people on the account. Our margin is about 18%. Ask me for the few numbers you still need, then give action cards.
```

<a id="output"></a>

## How to read the answer

Mode A always has the same shape. Read the conclusion first and see whether it describes your situation. If it misses, add one fact and ask for a rewrite.

```text
核心结论：one sentence.
一、触发法则定位
- 正在违背：rules you are drifting from
- 需要立刻激活：rules to use now
二、核心矛盾裁决：which of the 16 tensions, what to keep, what to drop.
三、《破茧法则》盲区拆解
- 要打破：`法则：标题（要打破）`, then what is wrong and what to do instead.
- 正向底线：`法则：标题`.
四、最小阻力行动：2–3 actions you can finish today.
```

Four things to check:

1. You see 法则： and a title. If that title is not a word-for-word line in the six files under [references](faze600/references), tell the model to replace it. Ask “这条的出处” when you want the book, chapter, and number.
2. （要打破） means the line is a trap. A title without those words is one to follow.
3. The last block should be a physical action, a sentence you will actually say, or a clear stop. If it stays abstract, reply: `第四段改成我今天 30 分钟内能做完的动作，不要抽象建议。` (Rewrite block four as an action I can finish in 30 minutes today.)
4. You do not need the number. The trap “人无完人” is the one written `法则：人无完人（要打破）`.

Mode B asks first and judges later. Answer with facts: which day, what you did, what it cost. Save general opinions for later.

<a id="examples"></a>

## What an answer looks like (short examples)

**Illustrative examples.** The three samples below are shortened so you can see the shape. They are not a live reply from a model, and they are not a judgment of you. Every cited title is copied from the skill file. A real session is longer, and it has to follow the facts you wrote.

English glosses after a citation are reading aids in this guide. The citation itself stays in Chinese, which is the format the skill requires.

### Example 1 · A hard decision (Mode A)

The question is the co-founder case in [Three things it helps with](#uses).

**核心结论 / Conclusion:** What is missing is a written floor (income, how many months cash lasts, the terms of the partnership), not courage.

**一、触发法则定位 / Rules**

- Use now: 法则：知道什么是重要的— know what matters; 法则：设定长期目标— set a long-term goal; 法则：有明确的使命— have a clear mission; 法则：不要借钱— do not borrow.

**二、核心矛盾裁决 / Tension**

Tension 10, "hold the plan vs. quit in time", and on the money side tension 12, "stay away from debt vs. leverage and favors". Write what you want in three years before you choose a path. Talk about the partnership as terms. Pause any part that only works if you borrow.

**三、《破茧法则》盲区拆解 / The trap and the floor**

- Trap, invert it: 法则：为自己找一个铁饭碗（要打破）— "get yourself an iron rice bowl".
- Floor, follow it: 法则：天下没有免费的午餐— there is no free lunch.

**四、最小阻力行动 / Actions**

1. Today, write three numbers: minimum monthly cost of living, how many months cash lasts, and the money the partnership asks you to put in.
2. Send the friend one sentence about terms only: "I need to see roles, equity, and how either of us can leave, before I decide."
3. Set a 20-minute stop. When it ends, close it, and do not take the loop to bed.

### Example 2 · Replaying something (Mode A)

**核心结论 / Conclusion:** This is the same recording played again. What you can still change is not yet an action, and what you cannot change is not yet closed.

**一、触发法则定位 / Rules**

- Drifting from: 法则：不要停留在过去— do not stay in the past; 法则：改变我们能改变的，放下无能为力的— change what you can, set down what you cannot.
- Use now: 法则：放弃也没关系— it is all right to drop it; 法则：知道何时放手，何时离开— know when to let go and when to leave.

**二、核心矛盾裁决 / Tension**

Tension 11, "live this step vs. face the long horizon". Keep one lesson. Execute only tonight's step.

**三、《破茧法则》盲区拆解 / The trap and the floor**

- Trap, invert it: 法则：仔细思考你的问题（要打破）— "think your problem through carefully". Calling the replay "thinking it through" is the habit this rule tells you to break.
- Floor, follow it: 法则：人不是一座孤岛— no one is an island.

**四、最小阻力行动 / Actions**

1. Write two lines: one thing you can still change, and one thing you cannot. Next to the second line, write "closed".
2. Pair the first line with an action that takes 15 minutes or less (send one message, or change one item on the calendar).
3. Then leave the topic. Do not replay it tonight.

### Example 3 · Level up your thinking (Mode B)

Target for this round: tension 10, "hold the plan vs. quit in time".

- Anchor to follow: 法则：设定长期目标— set a long-term goal.
- Trap, invert it (this is not a rule to obey): 法则：坚持依计划行事（要打破）— "stick to the plan no matter what".

About the last 30 days, answer with facts only:

1. Which plan had already lost its premise, while you still finished the old schedule? What did that extra effort cost?
2. What did you quit? Before you quit, what written "done" looked like — or was there no standard at all?
3. The last time you said "a little longer", were you holding the direction, or time you had already spent?

The rating waits for your answers. The sample stops here, because the rating depends on those facts.

<a id="get-file"></a>

## Getting the file, once more

You need the inner `faze600` folder: `SKILL.md` plus `references/` beside it. The instructions are about 7 KB. The titles live in the six book files.

1. From this page, open [faze600/SKILL.md](faze600/SKILL.md), or open <https://github.com/thundershi10/faze600/blob/main/faze600/SKILL.md>.
2. Click **Raw** (plain text; it may say Download, or it may be inside "⋯").
3. Download the file, or select all and copy.
4. Alternate direct link: <https://raw.githubusercontent.com/thundershi10/faze600/main/faze600/SKILL.md>
5. Alternate zip: on the repository page, **Code → Download ZIP**, then open the inner `faze600/` and take both `SKILL.md` and `references/`.

Prefer upload over paste. About 54 KB is small for current models. The limit that bites is usually the length of the box on the website.

<a id="chatgpt"></a>

## ChatGPT

Site: [chatgpt.com](https://chatgpt.com). Official project help: [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt). Button names change between the website, the phone app, and plans. When a label differs, follow the control that uploads a file.

### ChatGPT: this chat only

1. Open [chatgpt.com](https://chatgpt.com) and sign in.
2. Start a new chat.
3. Click "+" or the paperclip beside the box. A common label is Add file or Attach.
4. Choose `SKILL.md` and every file in `references/`. If the site refuses `.md`, rename the copies to `.txt`. If the box accepts only one extra file, upload `faze600-SKILL.md` and the combined `faze600-references.md` from the kit instead.
5. In the same message, paste the "one-off" block from [Starter](#starter), and send.
6. Wait for the one-sentence confirmation, then send one of the [first three prompts](#try-these).

### ChatGPT: a Project (permanent)

The official flow is: in the sidebar, hover Projects and click "+" for a new project; upload files onto the project; open instructions from the upper-right "•••" menu, then Project settings, then Instructions. On a phone, you may start from the plus button.

1. In the sidebar, find **Projects**. If that word is missing, keep uploading once per chat. A custom GPT is not the lasting substitute. See the next section.
2. Create a project named `极简人生法则600`.
3. Open the project, open the more-options control (often "•••") in the upper right, and find **Instructions** in project settings. Some versions put the instruction field on the project page itself.
4. Paste the [short standing instruction](#starter) and save. That box is for the short text. Leave the full file to the upload.
5. Upload the instructions and the titles onto the project. OpenAI's help says a free account can hold about 5 files per project, which is not enough for the 11 files in `references/`. Use the two files in the [ChatGPT kit](dist/faze600-chatgpt.zip): `faze600-SKILL.md` and the combined `faze600-references.md`. When the project accepts more files, upload the separate files in `references/` and skip the combined file.
6. From then on, start new chats inside this project. A normal chat outside it cannot see the file.

### ChatGPT: a custom GPT (retiring)

OpenAI's [retirement FAQ](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq) schedules custom GPTs to stop on **11 December 2026**. Some FedRAMP and workspace accounts are deferred to 28 February 2027. Follow the notice on the account. The setup that remains is a Project, or uploading the file in each chat.

The kit is still here: [dist/faze600-chatgpt.zip](dist/faze600-chatgpt.zip). It has the name, description, four conversation starters, Instructions, plus `faze600-SKILL.md`, `references/`, and the combined `faze600-references.md` for Knowledge. Build one only if the workspace still shows **Create**. The help page names the entry **Explore GPTs**, or [chatgpt.com/gpts](https://chatgpt.com/gpts). Personal accounts, including Plus and Pro, cannot create a new GPT according to [Creating and editing GPTs](https://help.openai.com/en/articles/8554397-creating-and-editing-gpts). The clicks are in `安装说明.md` inside the zip.

When sharing is available, the documented levels include **Invite-only** (on a personal account, that is only you) and **Anyone with the link**. Turn **Web search** off. **Code Interpreter & Data Analysis** is optional.

If Settings also has Custom instructions, that field is a short preference for every chat. It will not hold this file. Keep the full text on the project or on the GPT's knowledge.

<a id="gemini"></a>

## Gemini

Site: [gemini.google.com](https://gemini.google.com).

On personal Google accounts, Gems have been moving to Skills since November 2026: around 17 November 2026 Gems became read-only, and around 17 December 2026 they are removed from personal accounts. Work and school accounts follow a later schedule. So a new setup on a personal account goes through Skills. If your account can still edit Gems, Gems still work. Official pages: [Create skills](https://support.google.com/gemini/answer/17094296), [Gems transition](https://support.google.com/gemini/answer/18560919), [Use Gems](https://support.google.com/gemini/answer/15146780). If a menu name differs, follow the words on your screen.

### Gemini: this chat only

1. Open [gemini.google.com](https://gemini.google.com) and sign in.
2. Start a new chat.
3. Click "+" on the message box and upload `SKILL.md` plus every file in `references/`. If `.md` is refused, rename the copies to `.txt`. If the box accepts only one extra file, upload the combined `faze600-references.md` from the kit.
4. Send the "one-off" block from [Starter](#starter).
5. After the confirmation, ask your question.

### Gemini: Skills (permanent, current path on personal accounts)

1. Open [gemini.google.com](https://gemini.google.com).
2. In the sidebar, click **Customize**. If you do not see it, click **More** first.
3. Click **Skills**.
4. Click **Create**, then **Upload**.
5. Select the inner `faze600` folder. Its first level is `SKILL.md` and `references/`. If the page accepts only a zip, use the [Gemini archive](#advanced): `SKILL.md` and `references/` have to sit at the top of the zip. Gemini rejects the Claude archive, because that one hides the files inside a `faze600/` folder. Do not upload a zip of the whole repository. The outer layer of that zip is the README. `SKILL.md` alone is not enough. The titles are in `references/`.
6. Check that the name is `faze600`. If you want, add the [short standing instruction](#starter) to the instructions field.
7. Click **Create**.
8. In a later chat, type `/faze600`. Google's help says the slash may later become `@`. You can also just describe the situation.

If the site rejects the name, leave the file unchanged and use the one-off upload above.

### Gemini: Gems (permanent, only if your account can still create one)

1. Open [gemini.google.com](https://gemini.google.com).
2. Find **Gems**, often in the sidebar or under Settings. Some accounts need More first. If Gems are read-only, you cannot create one. Use Skills above.
3. Click **New Gem**. Name it `极简人生法则600`. Paste the [short standing instruction](#starter) into the instructions. That field has a length limit and will not hold the full file.
4. Under **Knowledge**, click **Add files** and upload `SKILL.md` plus every file in `references/`. You may need to scroll to find Knowledge. If the file cap is too small, upload the combined `faze600-references.md` from the kit instead of the eleven separate files. Do not leave only the instruction file.
5. Click **Save**. Next time, open this Gem before you ask.

<a id="claude"></a>

## Claude

Site: [claude.ai](https://claude.ai). Project help: [How to create and manage projects](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects). Skill help: [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude), [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills). Claude's projects and skills are both changing. The paths below follow the current help articles, and they say where the screen may differ.

### Claude: this chat only

1. Open [claude.ai](https://claude.ai) and sign in.
2. Start a new chat.
3. Click "+" or the paperclip and upload `SKILL.md` plus every file in `references/`. If `.md` is refused, rename the copies to `.txt`. If the box accepts only one extra file, upload the combined `faze600-references.md`.
4. Send the [starter](#starter).
5. After the confirmation, ask.

### Claude: a Project (permanent)

1. Click **Projects** on the left, or open [claude.ai/projects](https://claude.ai/projects).
2. Click **New Project**. Name it `极简人生法则600`. The help article says Claude does not receive the project name and description themselves, so the rules have to live in the two places below.
3. In project knowledge, click "+" and upload `SKILL.md` plus every file in `references/`. Knowledge is often on the right side of the project page. If a redesign moves it, use the area that accepts a file upload. If the file cap is too small, upload the combined `faze600-references.md`.
4. Click **Set project instructions**, paste the [short standing instruction](#starter), and save.
5. Start new chats inside this project. Chats outside it cannot see the file.
6. Free accounts can create a limited number of projects (the help article says a maximum of five). On a team or enterprise account, if you see both a new project type and a classic one, pick the one that accepts files and instructions.

### Claude: upload a skill (permanent)

A computer is the easy way. On a phone, use a Project instead.

1. Compress only the inner `faze600` folder (the one that contains `SKILL.md` and `references/` directly). In Finder or File Explorer, right-click that folder and choose compress. Do not compress the whole repository, and do not compress `SKILL.md` by itself.
2. On claude.ai, open **Customize → Skills**. If you do not see it, check Settings for Skills and for code execution. The help article says this feature needs code execution. If the button is unavailable, use a Project.
3. Click "+", then **Create skill**, then **Upload a skill**.
4. Upload the zip. Inside the zip the paths must be `faze600/SKILL.md` and `faze600/references/`. The folder name has to match the skill name `faze600`.
5. Turn the skill on in the skills list.
6. Start a new chat and describe the situation.

The terminal commands for this zip are the Claude block in [Advanced install](#advanced), with a plain-language line for each command. If upload fails, put `SKILL.md` and `references/` into project knowledge and leave the files unedited.

<a id="grok"></a>

## Grok

Use [grok.com](https://grok.com). Older hosts (for example grok.x.ai) sometimes miss features such as Projects. Official upload help: [How do I upload files to Grok?](https://grok.com/help/files-and-data/how-do-i-upload-files-to-grok). Markdown (`.md`) is in the supported types: [What file types can I upload?](https://grok.com/help/files-and-data/what-file-types-can-i-upload-to-grok).

The project page is [grok.com/project](https://grok.com/project). Public xAI pages confirm that address. How instructions and files behave inside a project can change by version. The steps below follow the usual Projects control. If your sidebar says Library or Workspaces, open the place that holds both an instruction field and files.

### Grok: this chat only

1. Open [grok.com](https://grok.com) and sign in.
2. Start a new chat.
3. Click "+" beside the box and choose `SKILL.md` plus every file in `references/`, or drag those files into the window. If the box accepts only one extra file, upload the combined `faze600-references.md`.
4. Send the [starter](#starter).
5. After the confirmation, ask.

### Grok: a Project (permanent)

1. Open [grok.com/project](https://grok.com/project), or find **Projects** in the sidebar. Some versions put it under Library. Some call it Workspaces.
2. Create a project named `极简人生法则600`.
3. Find that project's instructions (the label and the position vary) and paste the [short standing instruction](#starter).
4. Upload `SKILL.md` and `references/` onto the project. If the file cap is too small, upload the combined `faze600-references.md` instead of the separate reference files.
5. Start later chats from inside the project. A chat outside it does not pick up these files on its own.
6. If profile settings also have Custom instructions, that field is a short preference for every chat. It will not hold the full file. Keep the full text on the project.
7. If you cannot find a project control, upload with "+" each time. You can still ask today.

<a id="other-apps"></a>

## Doubao, Kimi, and others

Doubao kit: [dist/faze600-doubao.zip](dist/faze600-doubao.zip). It has the name, intro, opening line, a short persona (922 characters) and a longer optional one, plus `faze600-SKILL.md`, a `.txt` copy, `references/`, and the combined `faze600-references.md`. The steps are in `安装说明.md` inside the zip. DeepSeek, Kimi, Tongyi Qianwen, and Yuanbao can reuse the "upload the files in a chat" path from that note.

These products do not share one set of buttons. The shared path is three steps. Then use the table to see whether an agent builder exists.

1. Open a site from the table, sign in, and start a new chat.
2. Click "+", the paperclip, or "upload file", and choose `SKILL.md` plus every file in `references/`. If `.md` is refused, rename the copies to `.txt`. If the box accepts only one extra file, upload the combined `faze600-references.md`. If upload does not exist at all, see [The file is too long to paste](#faq).
3. Send the [starter](#starter). After the confirmation, describe one concrete situation.

For a permanent setup, look for "智能体" (agent), "创建智能体" (create an agent), or "助手" (assistant). Name it `极简人生法则600`, paste the [short standing instruction](#starter) into the persona or instructions, and upload `SKILL.md` plus `references/` (or the combined `faze600-references.md`) as knowledge. If those words are not on the page, upload each time. You do not need to hunt through every menu.

| Product | Open | Permanent entry (the label changes) |
| --- | --- | --- |
| Doubao 豆包 | [doubao.com](https://www.doubao.com) | 智能体 (agent). Kit: [dist/faze600-doubao.zip](dist/faze600-doubao.zip) |
| Kimi | [kimi.com](https://www.kimi.com) | 智能体, or Kimi+ |
| DeepSeek | [chat.deepseek.com](https://chat.deepseek.com) | The website often has no separate agent builder. Upload each time |
| Tongyi Qianwen 通义千问 | [qianwen.com](https://www.qianwen.com) | 智能体 |
| Tencent Yuanbao 腾讯元宝 | [yuanbao.tencent.com](https://yuanbao.tencent.com) | 智能体. Inside WeChat, use it if that entry can upload a file |
| ChatGLM 智谱清言 | [chatglm.cn](https://chatglm.cn) | 智能体 |

<a id="starter"></a>

## Starter and short standing instruction

Copy either block whole. Send the one-off block with the file. Paste the short standing instruction only into the instruction field of a Project, Gem, Skill, GPT, or agent. The full text still comes from the uploaded file.

One-off (after upload):

```text
请先读我上传的 SKILL.md（3.0）和 references 里的文件，并严格按照它工作。用一句话确认：你是 faze600 教练；安全熔断优先；简单问题用几句话回答；标题只写「法则：标题」。然后停下来等我说具体情况。不要编造法则，不要先给建议。
```

In English, that says: read the uploaded SKILL.md (3.0) and the references, and follow them. In one sentence, confirm that you are the faze600 coach, that the safety stop comes first, that a simple question gets a few sentences, and that a title is shown as 法则： plus the title. Then wait. Do not invent rules, and do not advise yet.

Short standing instruction:

```text
你是 faze600 认知教练（3.0）。运行规则在已上传的 SKILL.md，标题和索引在 references。安全熔断优先。简单问题两到四句，不要小标题。只会问一个会改变下一步的问题，并给一句临时判断。对用户只写「法则：标题」；破茧 1–100 加「（要打破）」并说明错在哪。不要主动写书名、篇名、编号。用户说「模式 C」就做商业深分析。库外工具写成「库外工具·T编号」。禁止编造法则，禁止空话。
```

In English, that says: you are the faze600 coach (3.0). The runtime rules are in SKILL.md and the titles are in references. The safety stop comes first. A simple question is two to four sentences, with no headings. Ask only one question when the answer would change the next step, and give a provisional line with it. Show 法则： plus the title. Trap rules add （要打破）. If the user says Mode C, do the business analysis. Outside-the-book tools stay labeled 「库外工具·T编号」. Do not invent rules.

<a id="advanced"></a>

## Advanced install: Claude Code, Cursor, Codex

This section is for someone who already opens a terminal. A terminal is the window where you type commands. On macOS it is called Terminal. On Windows, open PowerShell. If you have never used one, go back to [Three steps](#quick-start) and upload the file in the browser.

A skills directory is the folder these apps scan for `SKILL.md`. `~` means your home directory (on a Mac that looks like `/Users/your-name`). After the folder is in place, there is no extra Run button. The app reads it the next time it starts.

The three apps look in different places:

| App | Where the folder goes | Official docs |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/faze600/SKILL.md` | [Extend Claude with skills](https://code.claude.com/docs/en/skills) |
| Cursor | `~/.cursor/skills/faze600/SKILL.md` | [Cursor Agent Skills](https://cursor.com/docs/skills) |
| Codex (current) | `~/.agents/skills/faze600/SKILL.md` | [Codex skills](https://developers.openai.com/codex/skills) |
| Codex (older path, still read) | `~/.codex/skills/faze600/SKILL.md` | Same docs, legacy path |

Cursor sometimes also reads `~/.claude/skills` and `~/.agents/skills`. The commands below still copy four times, so switching apps does not mean hunting for the file.

Install the app itself first (the `claude` command, the Cursor app, or Codex). The commands below only put the instruction file where that app can find it.

A repository is this project folder on GitHub. Clone (`git clone`) means download the whole folder to your computer.

### Mac and Linux

Paste the whole block into the terminal. What each line does is listed under the block.

```bash
git clone https://github.com/thundershi10/faze600.git
cd faze600
rm -rf ~/.claude/skills/faze600 ~/.cursor/skills/faze600 ~/.agents/skills/faze600 ~/.codex/skills/faze600
mkdir -p ~/.claude/skills ~/.cursor/skills ~/.agents/skills ~/.codex/skills
cp -R faze600 ~/.claude/skills/
cp -R faze600 ~/.cursor/skills/
cp -R faze600 ~/.agents/skills/
cp -R faze600 ~/.codex/skills/
ls ~/.claude/skills/faze600/SKILL.md
ls ~/.cursor/skills/faze600/SKILL.md
ls ~/.agents/skills/faze600/SKILL.md
ls ~/.codex/skills/faze600/SKILL.md
```

1. `git clone` downloads the repository into the current folder and creates a directory named `faze600`. If the terminal says `git` is missing, install it from [git-scm.com](https://git-scm.com) and open the terminal again. If it says the repository does not exist, or it asks you to sign in, the repository is probably still private.
2. `cd faze600` moves into that directory. The later copies must run here, because the skill folder is a second `faze600` inside the repository.
3. `rm -rf` deletes only an older copy of this skill at those four paths, so a reinstall is clean. It does not delete your other files. If those folders do not exist yet, this line still succeeds.
4. `mkdir -p` creates the skills directories. `-p` means "do not complain if it already exists", and it creates missing parent folders too.
5. Each `cp -R` is a recursive copy. It copies the inner `faze600` (the one that contains `SKILL.md` and `references/`) into one skills directory. Copying `SKILL.md` alone is not enough.
6. Each `ls` is a check. When a line prints a path ending in `SKILL.md`, that copy is in place. `No such file` means you were not in the cloned repository. `pwd` prints the folder you are in.

To install into the current project only, instead of for the whole computer: finish the `cd faze600` above so you are at the repository root (you can see `README.md`), then run the block below. A path with no `~` means "this folder". The block creates `.claude`, `.cursor`, and `.agents` here. Skip it if you are not opening this repository in an editor.

```bash
SKILL_SRC="$(pwd)/faze600"
mkdir -p .claude/skills .cursor/skills .agents/skills
rm -rf .claude/skills/faze600 .cursor/skills/faze600 .agents/skills/faze600
cp -R "$SKILL_SRC" .claude/skills/
cp -R "$SKILL_SRC" .cursor/skills/
cp -R "$SKILL_SRC" .agents/skills/
ls .claude/skills/faze600/SKILL.md .cursor/skills/faze600/SKILL.md .agents/skills/faze600/SKILL.md
```

`pwd` prints the current folder. `SKILL_SRC` stores that location and then points at the inner `faze600` that contains `SKILL.md` and `references/`. To install into a different project, `cd` there first and change the first line to the clone location. If you cloned in your home directory, that line is `SKILL_SRC="$HOME/faze600/faze600"`. `$HOME` and `~` are the same home directory.

### Windows (PowerShell)

```powershell
git clone https://github.com/thundershi10/faze600.git
cd faze600
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.claude\skills", "$env:USERPROFILE\.cursor\skills", "$env:USERPROFILE\.agents\skills", "$env:USERPROFILE\.codex\skills" | Out-Null
Remove-Item -Recurse -Force -ErrorAction SilentlyContinue "$env:USERPROFILE\.claude\skills\faze600", "$env:USERPROFILE\.cursor\skills\faze600", "$env:USERPROFILE\.agents\skills\faze600", "$env:USERPROFILE\.codex\skills\faze600"
Copy-Item -Recurse -Force .\faze600 "$env:USERPROFILE\.claude\skills\faze600"
Copy-Item -Recurse -Force .\faze600 "$env:USERPROFILE\.cursor\skills\faze600"
Copy-Item -Recurse -Force .\faze600 "$env:USERPROFILE\.agents\skills\faze600"
Copy-Item -Recurse -Force .\faze600 "$env:USERPROFILE\.codex\skills\faze600"
Get-Item "$env:USERPROFILE\.claude\skills\faze600\SKILL.md", "$env:USERPROFILE\.cursor\skills\faze600\SKILL.md", "$env:USERPROFILE\.agents\skills\faze600\SKILL.md", "$env:USERPROFILE\.codex\skills\faze600\SKILL.md"
```

`$env:USERPROFILE` is the Windows home directory. `New-Item` creates folders. `Remove-Item` deletes only an old faze600 copy. `Copy-Item -Recurse` is the Windows counterpart of `cp -R`. If the last `Get-Item` prints four `SKILL.md` paths, the install is in place.

### Separate zips for Claude and Gemini

The two products want different archive shapes. Run these at the repository root (the folder that contains both `README.md` and the inner `faze600` directory).

Ready-made 3.0 archives: [dist/faze600-claude.zip](dist/faze600-claude.zip) (the paths inside are `faze600/SKILL.md` and `faze600/references/`) and [dist/faze600-gemini.zip](dist/faze600-gemini.zip) (`SKILL.md` and `references/` at the top). The commands below rebuild them.

Claude wants the folder wrapped around the files, so the paths inside the zip are `faze600/SKILL.md` and `faze600/references/`:

```bash
zip -r faze600-claude.zip faze600
unzip -l faze600-claude.zip
```

`zip -r` packs the inner `faze600` folder. `unzip -l` lists the archive and does not extract it. The list should include `faze600/SKILL.md` and `faze600/references/`. If the first entry is `SKILL.md` with no `faze600/` in front, the archive has the wrong shape. Go back to the Claude section and compress the folder, not the file inside it.

Gemini wants `SKILL.md` and `references/` at the top of the zip. It rejects the Claude archive, because those files are one folder down:

```bash
cd faze600
zip -r ../faze600-gemini.zip SKILL.md references
cd ..
unzip -l faze600-gemini.zip
```

`cd faze600` enters the folder that holds the instruction file. `zip` writes the archive one level up, with `SKILL.md` and `references/` inside. `cd ..` returns to the repository root. `unzip -l` should list both `SKILL.md` and `references/`, with no `faze600/` in front. You can also skip the zip and, in Gemini's upload window, select this folder. Selecting `SKILL.md` alone is not enough.

### How to start after install

Reopen the app, or start a new session. The slash command differs by version.

- Claude Code: type `/faze600`, or just describe the situation. If it is missing from the list, try `/reload-skills`, or quit and run `claude` again. Docs: [Claude Code skills](https://code.claude.com/docs/en/skills).
- Cursor: in the Agent chat, type `/` and search for `faze600`. Some versions list discovered skills under Customize → Skills. Docs: [Cursor skills](https://cursor.com/docs/skills).
- Codex: type `/skills`, or write `$faze600` in a message. Docs: [Codex skills](https://developers.openai.com/codex/skills).

If you cannot find a slash command, describe the situation in plain language. When the description matches the skill's opening summary, the app often loads it on its own. You can still add: `请按模式 A 输出。` (Answer in Mode A.)

<a id="tensions"></a>

## The 16 tensions

When two volumes conflict, choose with this table instead of quoting both and stopping. The condition for each row is in [references/conflict-matrix.md](faze600/references/conflict-matrix.md).

| # | Tension | How to choose |
| --- | --- | --- |
| 1 | Excellence vs. refusing perfection | Take the 20% that decides the outcome to the limit. Finish the rest |
| 2 | Being visible vs. staying quiet | Visibility at work is an action. Keep assets and private life hard to see |
| 3 | Holding the line vs. refusing a public fight | Do not yield core interests. For a war of words, stop talking and leave the other person the face |
| 4 | Breaking the pattern vs. fitting the institution | Keep the manners and the vocabulary. Keep strategy and the core skill independent |
| 5 | Delegating vs. staying in control | Leave the path open. Lock the acceptance criteria |
| 6 | Full candor vs. strategic quiet | What you say is true. You do not have to say everything you know |
| 7 | Being ready to say yes vs. saying no | Yes to on-mission exploration inside the team. No to requests that leave the mission |
| 8 | No complaining at work vs. refusing fakery | Raise the problem in public with an option attached. Leave the mood in private |
| 9 | Managing how you look vs. not judging by looks | Judge other people by long-run behavior. Keep your own presentation decent |
| 10 | Holding the plan vs. quitting in time | Anchor the direction to the end state. Leave the path the moment the premise fails |
| 11 | This step vs. the long horizon | Choose with the long end in mind. Execute only the step in front of you |
| 12 | Staying out of debt vs. leverage and favors | No consumer debt. In business, prefer equity. Treat money with family and friends as money you can write off |
| 13 | Discount to keep the client vs. hold the floor price | Compute the walk-away price first. Above it, add measurable value. Below it, trade scope, terms, or term length |
| 14 | Obey the boss vs. hold your ground | Support the direction in public. Write ownership, the transition, and the scorecard as conditions |
| 15 | Stay out of factions vs. fight for the team | Fight only for something that can be written as a rule, through a formal channel, with no alliance |
| 16 | Cut quickly vs. do not do to others what you would not accept | Whether to act follows the numbers and the law. How to act is early, in writing, with lawful compensation and a way to save face |

<a id="books"></a>

## Six books and the counts

The Chinese series title is 《极简人生法则》. The counts below were checked line by line in the skill file: each volume runs from 1 through its last rule. The total is **682**.

| Volume | What is inside | Rules | Use it for |
| --- | --- | --- | --- |
| 极简生活法则 | Self, love, family and friends, society, happiness | 116 | Daily life, boundaries, mood |
| 极简工作法则 | Conduct, being judged, plans, speech, self-protection, fitting in, getting ahead, tactics, the system, competition, power | 107 | Actions at work |
| 极简管理法则 | The team, yourself, founders | 116 | Leading people, and starting something |
| 极简父母法则 | From steadiness through a child's adulthood, and your own parents. 11 chapters | 119 | Parenting |
| 财富的理想国 | Philosophy, getting wealth, getting more, keeping it, sharing it, other people's money | 117 | Money |
| 破茧法则 | Rules 1–100 are traps to break. Rules 101–107 are the floor to follow | 107 | In a diagnosis, invert 1–100 |
| Total | 6 volumes | 682 | |

<a id="daily"></a>

## Daily use

Bring one situation at a time. Before you send it, write three lines yourself: what happened, what you can control, and the one sentence you actually have to decide.

One rule a day, morning or before sleep:

```text
从 682 条里只抽 1 条。用一个我昨天可能做过的具体行为来问我。先不要讲道理，只问一个问题。
```

```text
Draw exactly 1 rule from the 682. Use it to ask me about one specific thing I may have done yesterday. Do not explain yet. Ask one question.
```

One review a week. Pick one real decision from this week:

```text
这是我本周一个真实决定：[用三句话写时间、动作和结果]。请按模式 A 复盘。行动只要两条，并且是这周还能做的。
```

```text
Here is one real decision from this week: [three sentences: when, what you did, what happened]. Review it with Mode A. Give only two actions, both still possible this week.
```

Put the "minimum-resistance actions" on today's list. After you do them, start another round and use Mode A to review whether you actually did them.

The tone is plain and direct, because the instruction file asks for that. It is not a verdict on you. You choose which line to use today. If a sentence is too harsh, reply with the fact you disagree with and ask for a rewrite from that fact.

<a id="tests"></a>

## Test results

These are simulated tests. The person who wrote the questions also played the model and then graded the answers. They were not run on ChatGPT, Gemini, Claude, Grok, or the Chinese apps. The scores are likely generous. The write-ups are [the 10-question test](docs/general-test-10-questions.md), [the 30-case stress test](docs/stress-test-30-cases.md), and [the 1.0 vs 2.0 comparison](docs/v2.0-ab-test.md).

- 10-question test, on v1.0: average **4.60/5**.
- 30-case agency test, also on v1.0: average **2.80/5**. By category, A 2.75, B 2.86, C 3.00, D 2.57. The lowest 3, rerun after the business-mode patch: A07 from 1 to 4, C04 from 1 to 3, D03 from 1 to 4.
- 6-case comparison, v1.0 to 2.0 averages: directness 2.33→4.67, the "that's it" feeling 2.33→4.33, a sense of relief 1.67→3.67, something you can do 2.83→4.50, citation accuracy 5.0→5.0.
- Citation check on the final drafts: **0** failures.

<a id="faq"></a>

## FAQ

### The file is too long to paste

Upload the files. Do not paste the six books into the box. Pasting only `SKILL.md` leaves the titles out, and the model cannot check them against the 682 list.

1. Use "+" in the chat or the project and upload `SKILL.md` plus every file in `references/`. If the box accepts only one extra file, upload the combined `faze600-references.md`.
2. If the site refuses `.md`, make copies and change only the file names to `.txt`.
3. If this product cannot upload files at all, use a chat that can, or use [Advanced install](#advanced). Do not split the instruction file into two messages and treat that as the title library.
4. If you have a computer and you are willing to install a developer tool, use [Advanced install](#advanced) and you will not need to paste again.

### The AI ignores the format, or cites a rule that does not exist

1. Start a new chat. In the old chat it has already drifted, and correcting it in place tends to get longer.
2. Upload `SKILL.md` and `references/` again, or confirm you are inside the Project, Gem, GPT, Skill, or agent where those files are attached.
3. Send the block below. If it still offers a number that is not in the file, add: `这条不在清单里，换成文件里真有的一条。` (That one is not in the list. Replace it with one that is.)

```text
停。只按 SKILL.md 的模式 A 输出：核心结论；一、触发法则定位；二、核心矛盾裁决；三、破茧盲区；四、最小阻力行动。引用只写「法则：标题」；要打破的写成「法则：标题（要打破）」。不要写书名、篇名、编号。标题必须能在文件里逐字找到。不要编造法则。
```

That block says: stop. Answer only in Mode A. Citations are 法则： plus the title, with （要打破） on traps. Do not write the book, chapter, or number. The title must be found word for word in the file. Do not invent rules.

### How to start a session

1. Start a new chat. If you set up a permanent home, create the chat inside that Project, Gem, GPT, Skill, or agent. A normal chat does not pick up the file by itself.
2. Confirm this chat can see `SKILL.md` and `references/`: attachments you just uploaded, or files already stored on the project. If only the instruction file is attached, the title library is still missing.
3. Send the [starter](#starter) and wait for the one-sentence confirmation.
4. Describe one situation: when, who was involved, what you already did, and the sentence you have to decide. Five problems in one message make it grab the wrong one.

<a id="rights"></a>

## Rights and license

The 682 rule titles come from Richard Templar's Rules series. The Chinese edition is collected as 《极简人生法则》, in six volumes: 《极简生活法则》, 《极简工作法则》, 《极简管理法则》, 《极简父母法则》, 《财富的理想国》, and 《破茧法则》. All rights in the original works remain with the author and the publishers. This repository includes the titles so they can be checked and practiced. It is not an authorized edition, and it is not a substitute for the books. Buying the books is recommended, so you can read the full arguments.

The [MIT license](LICENSE) covers only the original parts of this repository: the skill structure and coaching procedure, the arbitration matrix, and this documentation. MIT does not cover the book content. Treat the material as a non-commercial study aid.

This material is a thinking tool. It cannot replace counseling, medical care, legal advice, or financial advice. In severe distress, self-harm, or any risk of harm, contact a person and a professional first. In mainland China: national psychological hotline 12356; Shanghai 962525; Hope 24 hotline 400-161-9995; Beijing Crisis Research and Intervention Center 010-82951332. Emergencies: 120 or 110. [findahelpline.com](https://findahelpline.com) lists helplines elsewhere.

<a id="star"></a>

## Star this repository

If one of these three steps saved you a loop, click **Star** at the top right of the page.

A star is this site's bookmark. On a public repository, stars also help the next person find it in search. Stargazers: [github.com/thundershi10/faze600/stargazers](https://github.com/thundershi10/faze600/stargazers).

The Chinese guide has the same sections: [README.md](README.md).
