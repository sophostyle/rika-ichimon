/* =========================================================
   理科 一問一答 - app.js
   問題データは questions.json から読み込みます。
   1問の形式:
     {
       "part": "単元3 身のまわりの現象", // 単元（スタート画面の「単元」ボタン）
       "field": "第1章 光の世界",     // 章（スタート画面の「章」ボタン）
       "unit": "1-2 光の反射",        // 節（スタート画面の「節」ボタン）
       "text": "問題文",
       "answer": "反射角",            // 正解（画面に表示する形）
       "accept": ["はんしゃかく"],    // ほかに正解にする書き方（省略可）
       "explanation": "解説",         // 省略可
       "figure": "<svg>…</svg>",      // 図（省略可）
       "choices": ["ア", "イ", "ウ"], // 記号で選ぶ問題（省略可。あれば入力欄のかわりにボタン）
       "multi": true                  // すべて選ぶ問題（答えは "ア、ウ" のように「、」で区切る）
     }
   入力と正解は、全角/半角・カタカナ/ひらがな・空白・句読点のちがいを
   そろえてから比べます。
   ========================================================= */
(() => {
  "use strict";

  /* ---------- DOM参照 ---------- */
  const $ = (id) => document.getElementById(id);
  const el = {
    screenStart: $("screen-start"),
    screenQuiz: $("screen-quiz"),
    screenResult: $("screen-result"),

    dataStatus: $("data-status"),
    partField: $("part-field"),
    partOptions: $("part-options"),
    fieldField: $("field-field"),
    fieldOptions: $("field-options"),
    unitField: $("unit-field"),
    unitOptions: $("unit-options"),
    countOptions: $("count-options"),
    startBtn: $("start-btn"),
    startHint: $("start-hint"),
    mistakeBtn: document.getElementById("mistake-btn"),

    progressText: $("progress-text"),
    scoreText: $("score-text"),
    progressFill: $("progress-fill"),

    promptCategory: $("prompt-category"),
    promptDisplay: $("prompt-display"),
    promptFigure: $("prompt-figure"),
    choiceRow: $("choice-row"),
    multiSubmit: $("multi-submit"),
    answerForm: $("answer-form"),
    answerInput: $("answer-input"),
    submitBtn: $("submit-btn"),
    giveupBtn: $("giveup-btn"),
    feedback: $("feedback"),
    correctAnswer: $("correct-answer"),
    overrideBtn: $("override-btn"),
    explanation: $("explanation"),
    nextBtn: $("next-btn"),

    scoreFraction: $("score-fraction"),
    scoreRate: $("score-rate"),
    wrongSection: $("wrong-section"),
    wrongList: $("wrong-list"),
    reviewBtn: $("review-btn"),
    retryBtn: $("retry-btn"),
    homeBtn: $("home-btn"),
  };

  const ALL = "__all__";

  /* ---------- 状態 ---------- */
  const state = {
    allQuestions: [],
    selectedParts: [],    // 選んだ単元（いつも1つ以上）
    selectedFields: [],   // 選んだ章（空 = すべて）
    selectedUnits: [],    // 選んだ節（空 = すべて）。章がちがっても同じ名前があるので unitKey で持つ
    selectedCount: 10,
    sessionQuestions: [],
    currentIndex: 0,
    correctCount: 0,
    wrongQuestions: [],   // { q, mine }
    answered: false,
    lastResultWrong: [],
  };

  /* ---------- 答えの比べ方 ---------- */
  function normalize(s) {
    return String(s)
      .normalize("NFKC")
      .toLowerCase()
      // カタカナ → ひらがな
      .replace(/[ァ-ヶ]/g, (c) => String.fromCharCode(c.charCodeAt(0) - 0x60))
      // 空白・句読点・かっこ・記号を取りのぞく
      .replace(/[\s、。，．,.・「」『』（）()［］\[\]〔〕"'！？!?]/g, "")
      // 長音や波線のゆれをそろえる
      .replace(/[ｰ－−—―〜~]/g, "ー");
  }

  function answerSet(s) {
    return String(s).split(/[、,，\s]+/).filter(Boolean).sort().join("、");
  }

  function isCorrectAnswer(q, input) {
    if (q.multi) return answerSet(input) === answerSet(q.answer);
    const mine = normalize(input);
    if (mine === "") return false;
    const candidates = [q.answer, ...(Array.isArray(q.accept) ? q.accept : [])];
    return candidates.some((c) => normalize(c) === mine);
  }

  /* ---------- まちがえた問題の記録（mistakes.js） ---------- */
  const MEMO = "rika";
  // 問題は「単元・章・節＋問題文＋答え」で見分ける（図の問題は同じ文がありうるため答えも使う）
  function idOf(q) {
    return [q.part, q.field, q.unit, q.text, q.answer].join("|");
  }

  /* ---------- データ読み込み ---------- */
  async function loadQuestions() {
    try {
      const res = await fetch("questions.json", { cache: "no-store" });
      if (!res.ok) throw new Error("HTTP " + res.status);
      const data = await res.json();
      if (!Array.isArray(data)) throw new Error("questions.json の形式が不正です");

      const valid = data.filter(
        (q) => q && typeof q.text === "string" && q.text.trim() !== "" &&
               typeof q.answer === "string" && q.answer.trim() !== ""
      );
      state.allQuestions = valid;

      if (valid.length < 1) {
        showDataError("問題データがありません。questions.json を確認してください。");
        return;
      }
      if (valid.length !== data.length) {
        el.dataStatus.textContent = `注意: questions.json 内に読み込めない項目が ${data.length - valid.length} 件ありました。`;
      }

      state.selectedParts = partList().slice(0, 1);
      resetFieldAndUnit();
      renderPartOptions();
      renderFieldOptions();
      renderUnitOptions();
      updateStartHint();
      el.startBtn.disabled = false;
    } catch (err) {
      console.error(err);
      showDataError(
        "questions.json を読み込めませんでした。ブラウザで直接 index.html を開いている場合、" +
        "ローカルサーバーやホスティング経由（Vercel等）で開き直してください。"
      );
    }
  }

  function showDataError(message) {
    el.dataStatus.textContent = message;
    el.startHint.textContent = "";
    el.startBtn.disabled = true;
  }

  /* ---------- ユーティリティ ---------- */
  function shuffle(array) {
    const a = array.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function uniqueInOrder(values) {
    return [...new Set(values.filter((v) => typeof v === "string" && v !== ""))];
  }

  function partList() {
    return uniqueInOrder(state.allQuestions.map((q) => q.part));
  }

  // 複数選択：押すたびに入れたり外したりする
  function toggle(list, value) {
    return list.includes(value) ? list.filter((v) => v !== value) : [...list, value];
  }

  function fieldKey(q) { return q.part + "|" + q.field; }
  function unitKey(q) { return fieldKey(q) + "|" + q.unit; }

  function questionsInPart() {
    return state.allQuestions.filter((q) => state.selectedParts.includes(q.part));
  }

  function questionsInField() {
    const inPart = questionsInPart();
    if (state.selectedFields.length === 0) return inPart;
    return inPart.filter((q) => state.selectedFields.includes(fieldKey(q)));
  }

  function poolForCategory() {
    const inField = questionsInField();
    if (state.selectedUnits.length === 0) return inField;
    return inField.filter((q) => state.selectedUnits.includes(unitKey(q)));
  }

  // 単元は「すべて」を使わず、いつも1つ以上を選んだ状態にする。章と節は「すべて」から始める。
  function resetFieldAndUnit() {
    state.selectedFields = [];
    resetUnit();
  }

  function resetUnit() {
    state.selectedUnits = [];
  }

  function pickSessionQuestions(count) {
    // ふつうは選んだ範囲から、「まちがえた問題だけ」のときは記録にある問題だけから出す
    return Mistakes.pick(MEMO, shuffle(poolForCategory()), count, idOf);
  }

  /* ---------- 画面遷移・レンダリング ---------- */
  function showScreen(name) {
    el.screenStart.classList.toggle("hidden", name !== "start");
    el.screenQuiz.classList.toggle("hidden", name !== "quiz");
    el.screenResult.classList.toggle("hidden", name !== "result");
    window.scrollTo(0, 0);
  }

  // items は { value, label, group }。group が2種類以上あるときは、ボタンの間に見出しを入れる
  function renderOptionButtons(fieldset, container, items, selected, withAll = true) {
    if (items.length < 1) {
      fieldset.classList.add("hidden");
      return;
    }
    fieldset.classList.remove("hidden");
    container.innerHTML = "";
    const grouped = new Set(items.map((i) => i.group)).size > 1;
    let group = null;
    (withAll ? [{ value: ALL, label: "すべて" }, ...items] : items).forEach(({ value, label, group: g }) => {
      if (grouped && value !== ALL && g !== group) {
        group = g;
        const head = document.createElement("p");
        head.className = "option-group";
        head.textContent = g;
        container.appendChild(head);
      }
      const isSelected = value === ALL ? selected.length === 0 : selected.includes(value);
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "count-btn";
      btn.dataset.value = value;
      btn.textContent = label;
      btn.classList.toggle("is-selected", isSelected);
      btn.setAttribute("aria-pressed", String(isSelected));
      container.appendChild(btn);
    });
  }

  // 問題の一覧から、重複なしのボタンの一覧を作る
  function itemsOf(questions, keyOf, label, group) {
    const map = new Map();
    questions.forEach((q) => {
      if (q[label] && !map.has(keyOf(q))) map.set(keyOf(q), { value: keyOf(q), label: q[label], group: group(q) });
    });
    return [...map.values()];
  }

  function renderPartOptions() {
    const items = partList().map((p) => ({ value: p, label: p }));
    renderOptionButtons(el.partField, el.partOptions, items, state.selectedParts, false);
  }

  function renderFieldOptions() {
    const items = itemsOf(questionsInPart(), fieldKey, "field", (q) => q.part);
    renderOptionButtons(el.fieldField, el.fieldOptions, items, state.selectedFields);
  }

  function renderUnitOptions() {
    // 章が「すべて」のときは、節のボタンを出さない（数が多くなりすぎるため）
    if (state.selectedFields.length === 0) {
      el.unitField.classList.add("hidden");
      return;
    }
    const items = itemsOf(questionsInField(), unitKey, "unit", (q) => q.field);
    renderOptionButtons(el.unitField, el.unitOptions, items, state.selectedUnits);
  }

  function renderCountOptions() {
    el.countOptions.querySelectorAll(".count-btn").forEach((btn) => {
      btn.classList.toggle("is-selected", btn.dataset.count === String(state.selectedCount));
    });
  }

  function updateStartHint() {
    const pool = poolForCategory();
    el.startHint.textContent = `この範囲の問題は全 ${pool.length} 問です。`;
    Mistakes.showButton(MEMO, pool, idOf);
  }

  function renderQuestion() {
    state.answered = false;
    const q = state.sessionQuestions[state.currentIndex];
    const total = state.sessionQuestions.length;
    const current = state.currentIndex + 1;

    el.progressText.textContent = `第 ${current} 問 / ${total} 問`;
    el.scoreText.textContent = `正解 ${state.correctCount}`;
    el.progressFill.style.width = `${((current - 1) / total) * 100}%`;

    el.promptCategory.textContent = [q.field, q.unit].filter(Boolean).join(" › ");
    el.promptDisplay.textContent = q.text;

    // 図（このアプリで作った SVG だけを入れる）
    if (q.figure) {
      el.promptFigure.innerHTML = q.figure;
      el.promptFigure.classList.remove("hidden");
    } else {
      el.promptFigure.innerHTML = "";
      el.promptFigure.classList.add("hidden");
    }

    // 記号で選ぶ問題は、入力欄のかわりにボタンを出す
    const isChoice = Array.isArray(q.choices) && q.choices.length > 0;
    el.answerForm.classList.toggle("hidden", isChoice);
    el.choiceRow.classList.toggle("hidden", !isChoice);
    el.choiceRow.innerHTML = "";
    el.multiSubmit.classList.toggle("hidden", !(isChoice && q.multi));
    el.multiSubmit.disabled = false;
    if (isChoice) {
      q.choices.forEach((c) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "pick-btn";
        btn.textContent = c;
        btn.dataset.value = c;
        el.choiceRow.appendChild(btn);
      });
    }

    el.answerInput.value = "";
    el.answerInput.disabled = false;
    el.answerInput.className = "answer-input";
    el.submitBtn.disabled = false;
    el.giveupBtn.disabled = false;

    el.feedback.className = "feedback hidden";
    el.feedback.innerHTML = "";
    el.correctAnswer.className = "correct-answer hidden";
    el.correctAnswer.innerHTML = "";
    el.overrideBtn.classList.add("hidden");
    el.explanation.className = "explanation hidden";
    el.explanation.textContent = "";
    el.nextBtn.classList.add("hidden");

    // パソコンではすぐ入力できるように。スマホでは画面が動かないよう、タップしてから入力。
    if (!isChoice && window.matchMedia("(pointer: fine)").matches) el.answerInput.focus();
  }

  function showCorrectAnswer(q) {
    el.correctAnswer.className = "correct-answer";
    el.correctAnswer.innerHTML = "正しい答え<strong></strong>";
    el.correctAnswer.querySelector("strong").textContent = q.answer;
  }

  function handleAnswer(input, gaveUp) {
    if (state.answered) return;
    const q = state.sessionQuestions[state.currentIndex];
    if (!gaveUp && input.trim() === "") {
      el.answerInput.focus();
      return;
    }
    state.answered = true;
    const isCorrect = !gaveUp && isCorrectAnswer(q, input);
    Mistakes.record(MEMO, idOf(q), isCorrect);

    el.answerInput.disabled = true;
    el.submitBtn.disabled = true;
    el.giveupBtn.disabled = true;
    el.answerInput.blur();
    const picked = q.multi ? answerSet(input).split("、") : [input];
    const right = q.multi ? answerSet(q.answer).split("、") : [q.answer];
    el.multiSubmit.disabled = true;
    el.multiSubmit.classList.add("hidden");
    el.choiceRow.querySelectorAll(".pick-btn").forEach((btn) => {
      btn.disabled = true;
      btn.classList.remove("is-selected");
      const v = btn.dataset.value;
      if (picked.includes(v)) btn.classList.add(right.includes(v) ? "is-correct" : "is-wrong");
      else if (right.includes(v)) btn.classList.add("is-answer");
    });

    if (isCorrect) {
      state.correctCount++;
      el.answerInput.classList.add("is-correct");
      el.feedback.className = "feedback is-correct";
      el.feedback.textContent = "正解！";
      // 別の書き方で正解したときは、教科書の書き方も見せる
      if (normalize(input) !== normalize(q.answer)) showCorrectAnswer(q);
    } else {
      el.answerInput.classList.add("is-wrong");
      el.feedback.className = "feedback is-wrong";
      el.feedback.textContent = gaveUp ? "答えを確認しよう" : "✕ 不正解";
      showCorrectAnswer(q);
      if (!gaveUp && !q.choices) el.overrideBtn.classList.remove("hidden");
      state.wrongQuestions.push({ q, mine: gaveUp ? "" : input.trim() });
    }

    if (q.explanation) {
      el.explanation.className = "explanation";
      el.explanation.textContent = q.explanation;
    }

    el.scoreText.textContent = `正解 ${state.correctCount}`;
    el.progressFill.style.width = `${((state.currentIndex + 1) / state.sessionQuestions.length) * 100}%`;

    const isLast = state.currentIndex === state.sessionQuestions.length - 1;
    el.nextBtn.textContent = isLast ? "結果を見る" : "次の問題";
    el.nextBtn.classList.remove("hidden");
  }

  // 表記のちがいで不正解になったとき、自分で正解に直す
  function overrideToCorrect() {
    const q = state.sessionQuestions[state.currentIndex];
    const idx = state.wrongQuestions.findIndex((w) => w.q === q);
    if (idx >= 0) state.wrongQuestions.splice(idx, 1);
    Mistakes.undoWrong(MEMO, idOf(q));
    state.correctCount++;
    el.answerInput.classList.remove("is-wrong");
    el.answerInput.classList.add("is-correct");
    el.feedback.className = "feedback is-correct";
    el.feedback.textContent = "正解にしました";
    el.overrideBtn.classList.add("hidden");
    el.scoreText.textContent = `正解 ${state.correctCount}`;
  }

  function goToNextQuestion() {
    state.currentIndex++;
    if (state.currentIndex >= state.sessionQuestions.length) {
      showResult();
    } else {
      renderQuestion();
      window.scrollTo(0, 0);
    }
  }

  function showResult() {
    const total = state.sessionQuestions.length;
    const percent = total > 0 ? Math.round((state.correctCount / total) * 100) : 0;
    el.scoreFraction.textContent = `${state.correctCount} / ${total} 正解`;
    el.scoreRate.textContent = `${percent}%`;

    state.lastResultWrong = state.wrongQuestions.map((w) => w.q);
    el.wrongList.innerHTML = "";

    if (state.wrongQuestions.length > 0) {
      el.wrongSection.classList.remove("hidden");
      el.reviewBtn.classList.remove("hidden");
      state.wrongQuestions.forEach(({ q, mine }) => {
        const li = document.createElement("li");
        li.innerHTML = `<div class="w-text"></div><div class="w-ans"></div><div class="w-mine"></div><div class="w-exp"></div>`;
        li.querySelector(".w-text").textContent = q.text;
        li.querySelector(".w-ans").textContent = `答え：${q.answer}`;
        li.querySelector(".w-mine").textContent = mine ? `あなたの答え：${mine}` : "";
        li.querySelector(".w-exp").textContent = q.explanation || "";
        el.wrongList.appendChild(li);
      });
    } else {
      el.wrongSection.classList.add("hidden");
      el.reviewBtn.classList.add("hidden");
    }

    Mistakes.showRetry(MEMO, poolForCategory(), idOf);
    showScreen("result");
  }

  /* ---------- 開始 ---------- */
  function beginSession(questions) {
    state.sessionQuestions = questions;
    state.currentIndex = 0;
    state.correctCount = 0;
    state.wrongQuestions = [];
    if (questions.length === 0) {
      showDataError("出題できる問題がありません。");
      showScreen("start");
      return;
    }
    showScreen("quiz");
    renderQuestion();
  }

  /* ---------- イベント ---------- */
  el.partOptions.addEventListener("click", (e) => {
    const btn = e.target.closest(".count-btn");
    if (!btn) return;
    const parts = toggle(state.selectedParts, btn.dataset.value);
    if (parts.length === 0) return; // 単元は1つ以上選んでおく
    state.selectedParts = parts;
    resetFieldAndUnit();
    renderPartOptions();
    renderFieldOptions();
    renderUnitOptions();
    updateStartHint();
  });

  el.fieldOptions.addEventListener("click", (e) => {
    const btn = e.target.closest(".count-btn");
    if (!btn) return;
    state.selectedFields = btn.dataset.value === ALL ? [] : toggle(state.selectedFields, btn.dataset.value);
    resetUnit();
    renderFieldOptions();
    renderUnitOptions();
    updateStartHint();
  });

  el.unitOptions.addEventListener("click", (e) => {
    const btn = e.target.closest(".count-btn");
    if (!btn) return;
    state.selectedUnits = btn.dataset.value === ALL ? [] : toggle(state.selectedUnits, btn.dataset.value);
    renderUnitOptions();
    updateStartHint();
  });

  el.countOptions.addEventListener("click", (e) => {
    const btn = e.target.closest(".count-btn");
    if (!btn) return;
    const raw = btn.dataset.count;
    state.selectedCount = raw === "all" ? "all" : Number(raw);
    renderCountOptions();
  });

  el.startBtn.addEventListener("click", () => {
    Mistakes.setOnly(false);
    beginSession(pickSessionQuestions(state.selectedCount));
  });
  el.mistakeBtn.addEventListener("click", () => {
    Mistakes.setOnly(true);
    beginSession(pickSessionQuestions(state.selectedCount));
  });

  el.answerForm.addEventListener("submit", (e) => {
    e.preventDefault();
    handleAnswer(el.answerInput.value, false);
  });
  // 漢字変換を確定する Enter で送信されないようにする（Safari 対策：keyCode 229）
  el.answerInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && (e.isComposing || e.keyCode === 229)) e.preventDefault();
  });
  el.giveupBtn.addEventListener("click", () => handleAnswer("", true));
  el.choiceRow.addEventListener("click", (e) => {
    const btn = e.target.closest(".pick-btn");
    if (!btn || btn.disabled) return;
    const q = state.sessionQuestions[state.currentIndex];
    if (q.multi) {
      btn.classList.toggle("is-selected");
      return;
    }
    handleAnswer(btn.dataset.value, false);
  });
  el.multiSubmit.addEventListener("click", () => {
    const vals = [...el.choiceRow.querySelectorAll(".pick-btn.is-selected")].map((b) => b.dataset.value);
    if (vals.length === 0) return;
    handleAnswer(vals.join("、"), false);
  });
  el.overrideBtn.addEventListener("click", overrideToCorrect);

  el.nextBtn.addEventListener("click", goToNextQuestion);
  el.retryBtn.addEventListener("click", () => beginSession(pickSessionQuestions(state.selectedCount)));
  el.reviewBtn.addEventListener("click", () => {
    if (state.lastResultWrong.length === 0) return;
    beginSession(shuffle(state.lastResultWrong));
  });
  el.homeBtn.addEventListener("click", () => {
    updateStartHint(); // まちがえた問題の数を新しくする
    showScreen("start");
  });

  // 回答後は Enter で次へ（漢字変換中の Enter は無視）
  document.addEventListener("keydown", (e) => {
    if (el.screenQuiz.classList.contains("hidden")) return;
    if (e.isComposing) return;
    if (state.answered && e.key === "Enter" && !el.nextBtn.classList.contains("hidden")) {
      e.preventDefault();
      el.nextBtn.click();
    }
  });

  /* ---------- 初期化 ---------- */
  renderCountOptions();
  loadQuestions();
})();
