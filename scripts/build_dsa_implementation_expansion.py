#!/usr/bin/env python3
"""Build additive, DRAFT-only four-language implementation examples for six DSA topics."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content/dsa"
MIGRATION = ROOT / "backend/src/main/resources/db/migration/V17__expand_dsa_language_implementations.sql"

# Each program is deliberately small and deterministic. The examples demonstrate
# one representative operation; they are teaching fixtures, not full submissions.
IMPLEMENTATIONS = {
    "two-pointers": {
        "python": ("Python 3.12", "two_pointers.py", "values = [1, 2, 4, 6, 10]\ntarget = 10\nleft, right = 0, len(values) - 1\nanswer = (-1, -1)\nwhile left < right:\n    total = values[left] + values[right]\n    if total == target:\n        answer = (left, right)\n        break\n    if total < target:\n        left += 1\n    else:\n        right -= 1\nprint(*answer)\n", "2 3\n"),
        "java": ("Java 21", "TwoPointersDemo.java", "public class TwoPointersDemo {\n    public static void main(String[] args) {\n        int[] values = {1, 2, 4, 6, 10}; int target = 10;\n        int left = 0, right = values.length - 1, a = -1, b = -1;\n        while (left < right) { int sum = values[left] + values[right]; if (sum == target) { a = left; b = right; break; } if (sum < target) left++; else right--; }\n        System.out.println(a + \" \" + b);\n    }\n}\n", "2 3\n"),
        "cpp": ("C++20", "two_pointers.cpp", "#include <iostream>\n#include <vector>\nint main() { std::vector<int> a{1,2,4,6,10}; int target=10, l=0, r=static_cast<int>(a.size())-1, x=-1, y=-1; while(l<r){int s=a[l]+a[r]; if(s==target){x=l;y=r;break;} if(s<target)++l;else --r;} std::cout<<x<<' '<<y<<'\\n'; }\n", "2 3\n"),
        "javascript": ("Node.js 22", "two_pointers.js", "const values = [1, 2, 4, 6, 10], target = 10;\nlet left = 0, right = values.length - 1, answer = [-1, -1];\nwhile (left < right) { const sum = values[left] + values[right]; if (sum === target) { answer = [left, right]; break; } if (sum < target) left++; else right--; }\nconsole.log(answer.join(' '));\n", "2 3\n"),
    },
    "sliding-window": {
        "python": ("Python 3.12", "sliding_window.py", "values = [2, 1, 5, 1, 3, 2]\nwindow = 3\ncurrent = sum(values[:window])\nbest = current\nfor right in range(window, len(values)):\n    current += values[right] - values[right - window]\n    best = max(best, current)\nprint(best)\n", "9\n"),
        "java": ("Java 21", "SlidingWindowDemo.java", "public class SlidingWindowDemo {\n    public static void main(String[] args) {\n        int[] a={2,1,5,1,3,2}; int k=3, sum=0; for(int i=0;i<k;i++) sum+=a[i]; int best=sum;\n        for(int right=k;right<a.length;right++){sum+=a[right]-a[right-k];best=Math.max(best,sum);} System.out.println(best);\n    }\n}\n", "9\n"),
        "cpp": ("C++20", "sliding_window.cpp", "#include <algorithm>\n#include <iostream>\n#include <vector>\nint main(){std::vector<int>a{2,1,5,1,3,2};int k=3,sum=0;for(int i=0;i<k;++i)sum+=a[i];int best=sum;for(int r=k;r<static_cast<int>(a.size());++r){sum+=a[r]-a[r-k];best=std::max(best,sum);}std::cout<<best<<'\\n';}\n", "9\n"),
        "javascript": ("Node.js 22", "sliding_window.js", "const values = [2, 1, 5, 1, 3, 2], k = 3;\nlet sum = values.slice(0, k).reduce((a, b) => a + b, 0), best = sum;\nfor (let right = k; right < values.length; right++) { sum += values[right] - values[right - k]; best = Math.max(best, sum); }\nconsole.log(best);\n", "9\n"),
    },
    "prefix-sums": {
        "python": ("Python 3.12", "prefix_sums.py", "values = [3, -2, 5, 1, 6]\nprefix = [0]\nfor value in values:\n    prefix.append(prefix[-1] + value)\nleft, right = 1, 3  # inclusive, zero-based\nprint(prefix[right + 1] - prefix[left])\n", "4\n"),
        "java": ("Java 21", "PrefixSumsDemo.java", "public class PrefixSumsDemo {\n    public static void main(String[] args) {\n        int[] a={3,-2,5,1,6}; int[] prefix=new int[a.length+1];\n        for(int i=0;i<a.length;i++) prefix[i+1]=prefix[i]+a[i];\n        int left=1,right=3; System.out.println(prefix[right+1]-prefix[left]);\n    }\n}\n", "4\n"),
        "cpp": ("C++20", "prefix_sums.cpp", "#include <iostream>\n#include <vector>\nint main(){std::vector<int>a{3,-2,5,1,6},p(a.size()+1);for(std::size_t i=0;i<a.size();++i)p[i+1]=p[i]+a[i];int l=1,r=3;std::cout<<p[r+1]-p[l]<<'\\n';}\n", "4\n"),
        "javascript": ("Node.js 22", "prefix_sums.js", "const values = [3, -2, 5, 1, 6], prefix = [0];\nfor (const value of values) prefix.push(prefix[prefix.length - 1] + value);\nconst left = 1, right = 3;\nconsole.log(prefix[right + 1] - prefix[left]);\n", "4\n"),
    },
    "hash-tables": {
        "python": ("Python 3.12", "hash_tables.py", "from collections import Counter\nwords = [\"banana\", \"apple\", \"banana\"]\nfor word in sorted(Counter(words)):\n    print(f\"{word}:{Counter(words)[word]}\")\n", "apple:1\nbanana:2\n"),
        "java": ("Java 21", "HashTablesDemo.java", "import java.util.*;\npublic class HashTablesDemo {\n    public static void main(String[] args) {\n        Map<String,Integer> counts=new HashMap<>(); for(String word:new String[]{\"banana\",\"apple\",\"banana\"}) counts.merge(word,1,Integer::sum);\n        counts.keySet().stream().sorted().forEach(word -> System.out.println(word+\":\"+counts.get(word)));\n    }\n}\n", "apple:1\nbanana:2\n"),
        "cpp": ("C++20", "hash_tables.cpp", "#include <iostream>\n#include <map>\n#include <string>\nint main(){std::map<std::string,int> c;for(const std::string w:{\"banana\",\"apple\",\"banana\"})++c[w];for(const auto&[w,n]:c)std::cout<<w<<':'<<n<<'\\n';}\n", "apple:1\nbanana:2\n"),
        "javascript": ("Node.js 22", "hash_tables.js", "const counts = new Map();\nfor (const word of [\"banana\", \"apple\", \"banana\"]) counts.set(word, (counts.get(word) ?? 0) + 1);\nfor (const word of [...counts.keys()].sort()) console.log(`${word}:${counts.get(word)}`);\n", "apple:1\nbanana:2\n"),
    },
    "breadth-first-search": {
        "python": ("Python 3.12", "breadth_first_search.py", "from collections import deque\ngraph = [[1, 2], [0, 3], [0, 3], [1, 2, 4], [3]]\nseen = {0}\nqueue = deque([0])\norder = []\nwhile queue:\n    node = queue.popleft()\n    order.append(node)\n    for neighbor in graph[node]:\n        if neighbor not in seen:\n            seen.add(neighbor)\n            queue.append(neighbor)\nprint(*order)\n", "0 1 2 3 4\n"),
        "java": ("Java 21", "BreadthFirstSearchDemo.java", "import java.util.*;\npublic class BreadthFirstSearchDemo {\n    public static void main(String[] args) {\n        int[][] g={{1,2},{0,3},{0,3},{1,2,4},{3}}; boolean[] seen=new boolean[g.length]; Queue<Integer> q=new ArrayDeque<>(); q.add(0); seen[0]=true; List<Integer> out=new ArrayList<>();\n        while(!q.isEmpty()){int u=q.remove();out.add(u);for(int v:g[u])if(!seen[v]){seen[v]=true;q.add(v);}} System.out.println(String.join(\" \",out.stream().map(String::valueOf).toList()));\n    }\n}\n", "0 1 2 3 4\n"),
        "cpp": ("C++20", "breadth_first_search.cpp", "#include <iostream>\n#include <queue>\n#include <vector>\nint main(){std::vector<std::vector<int>>g{{1,2},{0,3},{0,3},{1,2,4},{3}};std::vector<bool>seen(g.size());std::queue<int>q;q.push(0);seen[0]=true;bool first=true;while(!q.empty()){int u=q.front();q.pop();if(!first)std::cout<<' ';first=false;std::cout<<u;for(int v:g[u])if(!seen[v]){seen[v]=true;q.push(v);}}std::cout<<'\\n';}\n", "0 1 2 3 4\n"),
        "javascript": ("Node.js 22", "breadth_first_search.js", "const graph = [[1, 2], [0, 3], [0, 3], [1, 2, 4], [3]];\nconst seen = new Set([0]), queue = [0], order = [];\nfor (let head = 0; head < queue.length; head++) { const node = queue[head]; order.push(node); for (const next of graph[node]) if (!seen.has(next)) { seen.add(next); queue.push(next); } }\nconsole.log(order.join(' '));\n", "0 1 2 3 4\n"),
    },
    "depth-first-search": {
        "python": ("Python 3.12", "depth_first_search.py", "graph = [[1, 2], [0, 3], [0, 4], [1], [2]]\nseen = set()\norder = []\ndef dfs(node):\n    seen.add(node)\n    order.append(node)\n    for neighbor in graph[node]:\n        if neighbor not in seen:\n            dfs(neighbor)\ndfs(0)\nprint(*order)\n", "0 1 3 2 4\n"),
        "java": ("Java 21", "DepthFirstSearchDemo.java", "import java.util.*;\npublic class DepthFirstSearchDemo {\n    static void dfs(int u,int[][] g,boolean[] seen,List<Integer> out){seen[u]=true;out.add(u);for(int v:g[u])if(!seen[v])dfs(v,g,seen,out);}\n    public static void main(String[] args){int[][]g={{1,2},{0,3},{0,4},{1},{2}};List<Integer>out=new ArrayList<>();dfs(0,g,new boolean[g.length],out);System.out.println(String.join(\" \",out.stream().map(String::valueOf).toList()));}\n}\n", "0 1 3 2 4\n"),
        "cpp": ("C++20", "depth_first_search.cpp", "#include <iostream>\n#include <vector>\nvoid dfs(int u,const std::vector<std::vector<int>>&g,std::vector<bool>&seen,std::vector<int>&out){seen[u]=true;out.push_back(u);for(int v:g[u])if(!seen[v])dfs(v,g,seen,out);}\nint main(){std::vector<std::vector<int>>g{{1,2},{0,3},{0,4},{1},{2}};std::vector<bool>s(g.size());std::vector<int>o;dfs(0,g,s,o);for(std::size_t i=0;i<o.size();++i)std::cout<<(i?\" \":\"\")<<o[i];std::cout<<'\\n';}\n", "0 1 3 2 4\n"),
        "javascript": ("Node.js 22", "depth_first_search.js", "const graph = [[1, 2], [0, 3], [0, 4], [1], [2]], seen = new Set(), order = [];\nfunction dfs(node) { seen.add(node); order.push(node); for (const next of graph[node]) if (!seen.has(next)) dfs(next); }\ndfs(0);\nconsole.log(order.join(' '));\n", "0 1 3 2 4\n"),
    },
}

LANGUAGE = {"python": "Python", "java": "Java", "cpp": "C++", "javascript": "JavaScript"}
COMMAND = {"python": "python {filename}", "java": "javac {filename} && java {class_name}", "cpp": "g++ -std=c++20 {filename} -o app && ./app", "javascript": "node {filename}"}


def hx(value: str) -> str:
    return "CONVERT(0x" + value.encode("utf-8").hex() + " USING utf8mb4)"


def main() -> None:
    rows = []
    manifest = {"schemaVersion": 1, "status": "DRAFT", "reviewRequired": True, "topicCount": len(IMPLEMENTATIONS), "implementationCount": 0, "topics": []}
    for topic, languages in IMPLEMENTATIONS.items():
        manifest["topics"].append({"slug": topic, "status": "DRAFT", "languages": sorted(languages)})
        topic_expr = f"(SELECT id FROM dsa_topics WHERE slug={hx(topic)})"
        for language, (version, filename, code, expected) in languages.items():
            folder = CONTENT / "implementations" / language
            folder.mkdir(parents=True, exist_ok=True)
            (folder / filename).write_text(code, encoding="utf-8", newline="\n")
            manifest["implementationCount"] += 1
            digest = hashlib.sha256(code.encode("utf-8")).hexdigest()
            class_name = Path(filename).stem
            command = COMMAND[language].format(filename=filename, class_name=class_name)
            values = [topic_expr, hx(language), hx(LANGUAGE[language]), hx(version), hx(filename), hx(code), hx(digest), hx("PENDING"), hx("CI_TOOLCHAIN_REQUIRED"), hx(command), "NULL", "NULL", hx("DRAFT")]
            rows.append(
                "INSERT INTO dsa_implementations(topic_id,language_slug,language_name,language_version,filename,code,code_sha256,verification_status,verification_method,verification_command,verified_output,verified_at,status) "
                "SELECT " + ",".join(values) + " WHERE EXISTS (SELECT 1 FROM dsa_topics WHERE slug=" + hx(topic) + ") "
                "AND NOT EXISTS (SELECT 1 FROM dsa_implementations WHERE topic_id=" + topic_expr + " AND language_slug=" + hx(language) + ");"
            )
    manifest_path = CONTENT / "implementation-expansion.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    sql = [
        "-- Codivara DSA implementation expansion (V17).",
        "-- Additive, idempotent, DRAFT-only inserts. No existing implementation is overwritten.",
        "-- Verification status remains PENDING until the CI toolchain executes the source fixtures.",
        *rows,
    ]
    MIGRATION.write_text("\n".join(sql) + "\n", encoding="utf-8", newline="\n")
    print(f"Generated {manifest_path.relative_to(ROOT)} and {MIGRATION.relative_to(ROOT)}")
    print(f"Topics: {len(IMPLEMENTATIONS)}; implementations: {manifest['implementationCount']}; all remain DRAFT/PENDING")


if __name__ == "__main__":
    main()
