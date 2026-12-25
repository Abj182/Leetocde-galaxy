"""Save your solved LeetCode problems to solved.json.

pip install requests
python fetch_solved.py

It asks for two cookies from your logged-in browser (F12 > Application >
Cookies > leetcode.com). Treat LEETCODE_SESSION like a password.
"""
import json

import requests

QUERY = """
query q($categorySlug: String, $limit: Int, $skip: Int, $filters: QuestionListFilterInput) {
  problemsetQuestionList: questionList(categorySlug: $categorySlug, limit: $limit, skip: $skip, filters: $filters) {
    total: totalNum
    questions: data { id: questionFrontendId title slug: titleSlug difficulty topicTags { name } }
  }
}
"""


def main():
    session = input("LEETCODE_SESSION: ").strip()
    csrf = input("csrftoken: ").strip()
    headers = {"Referer": "https://leetcode.com/problemset/", "x-csrftoken": csrf}
    cookies = {"LEETCODE_SESSION": session, "csrftoken": csrf}
    solved, skip, total = [], 0, 1

    while skip < total:
        variables = {"categorySlug": "", "limit": 100, "skip": skip, "filters": {"status": "AC"}}
        reply = requests.post("https://leetcode.com/graphql/", json={"query": QUERY, "variables": variables},
                              headers=headers, cookies=cookies, timeout=30)
        reply.raise_for_status()
        page = reply.json()["data"]["problemsetQuestionList"]
        total = page["total"]
        if not page["questions"]:
            break
        for q in page["questions"]:
            q["tags"] = [t["name"] for t in q.pop("topicTags")]
            solved.append(q)
        skip += len(page["questions"])

    with open("solved.json", "w", encoding="utf-8") as f:
        json.dump(solved, f, indent=1)
    print(f"Saved {len(solved)} problems to solved.json (expected about 224).")
    if len(solved) > 1000:
        print("That is far too many: the cookies were probably not accepted. Copy them again.")


if __name__ == "__main__":
    main()
