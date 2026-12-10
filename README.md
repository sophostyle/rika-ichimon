# rika-ichimon

理科の一問一答クイズです。問題を読んで答えを入力します（漢字でもひらがなでも正解になります）。

## 問題の追加

`tools/build_questions.py`（単元1は `tools/q_unit1.py`、単元2は `tools/q_unit2.py`）の表に問題を足して、次を実行すると `questions.json` が作り直されます。

```
python3 tools/build_questions.py
```

1問の形：

```json
{ "part": "単元3 身のまわりの現象", "field": "第1章 光の世界", "unit": "1-2 光の反射", "text": "問題文", "answer": "反射角", "accept": ["はんしゃかく"], "explanation": "解説" }
```

- `part`：単元、`field`：章、`unit`：節（スタート画面のボタンになります）
- `answer`：正しい答え、`accept`：ほかに正解にする書き方
- `explanation`：答えたあとに出る解説
