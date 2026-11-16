#!/usr/bin/env python3
"""Build second additive DRAFT-only batch of four-language DSA implementations."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content/dsa"
MIGRATION = ROOT / "backend/src/main/resources/db/migration/V18__expand_dsa_language_implementations_batch_2.sql"

IMPLEMENTATIONS = {
    "recursion": {
        "python": ("Python 3.12", "recursion_sum.py", "def total(values, index=0):\n    if index == len(values):\n        return 0\n    return values[index] + total(values, index + 1)\n\nprint(total([1, -2, 3, 4, 5]))\n", "11\n"),
        "java": ("Java 21", "RecursionSumDemo.java", "public class RecursionSumDemo {\n    static int sum(int[] a, int index) { return index == a.length ? 0 : a[index] + sum(a, index + 1); }\n    public static void main(String[] args) { System.out.println(sum(new int[]{1, -2, 3, 4, 5}, 0)); }\n}\n", "11\n"),
        "cpp": ("C++20", "recursion_sum.cpp", "#include <iostream>\n#include <vector>\nint sum(const std::vector<int>&a,std::size_t i){return i==a.size()?0:a[i]+sum(a,i+1);}\nint main(){std::cout<<sum({1,-2,3,4,5},0)<<'\\n';}\n", "11\n"),
        "javascript": ("Node.js 22", "recursion_sum.js", "function sum(values, index = 0) { return index === values.length ? 0 : values[index] + sum(values, index + 1); }\nconsole.log(sum([1, -2, 3, 4, 5]));\n", "11\n"),
    },
    "merge-sort": {
        "python": ("Python 3.12", "merge_sort.py", "def merge_sort(values):\n    if len(values) <= 1:\n        return values\n    middle = len(values) // 2\n    left, right = merge_sort(values[:middle]), merge_sort(values[middle:])\n    merged = []\n    i = j = 0\n    while i < len(left) and j < len(right):\n        if left[i] <= right[j]: merged.append(left[i]); i += 1\n        else: merged.append(right[j]); j += 1\n    return merged + left[i:] + right[j:]\nprint(*merge_sort([5, 2, 4, 6, 1, 3]))\n", "1 2 3 4 5 6\n"),
        "java": ("Java 21", "MergeSortDemo.java", "import java.util.*;\npublic class MergeSortDemo {\n    static int[] sort(int[] a){if(a.length<2)return a;int m=a.length/2;int[] l=sort(Arrays.copyOfRange(a,0,m)),r=sort(Arrays.copyOfRange(a,m,a.length)),o=new int[a.length];int i=0,j=0,k=0;while(i<l.length&&j<r.length)o[k++]=l[i]<=r[j]?l[i++]:r[j++];while(i<l.length)o[k++]=l[i++];while(j<r.length)o[k++]=r[j++];return o;}\n    public static void main(String[] args){System.out.println(String.join(\" \",Arrays.stream(sort(new int[]{5,2,4,6,1,3})).mapToObj(String::valueOf).toList()));}\n}\n", "1 2 3 4 5 6\n"),
        "cpp": ("C++20", "merge_sort.cpp", "#include <iostream>\n#include <vector>\nstd::vector<int> sortv(const std::vector<int>&a){if(a.size()<2)return a;auto m=a.size()/2;std::vector<int>l(a.begin(),a.begin()+m),r(a.begin()+m,a.end());l=sortv(l);r=sortv(r);std::vector<int>o;std::size_t i=0,j=0;while(i<l.size()&&j<r.size())o.push_back(l[i]<=r[j]?l[i++]:r[j++]);while(i<l.size())o.push_back(l[i++]);while(j<r.size())o.push_back(r[j++]);return o;}\nint main(){auto a=sortv({5,2,4,6,1,3});for(std::size_t i=0;i<a.size();++i)std::cout<<(i?\" \":\"\")<<a[i];std::cout<<'\\n';}\n", "1 2 3 4 5 6\n"),
        "javascript": ("Node.js 22", "merge_sort.js", "function mergeSort(a) { if (a.length < 2) return a; const m = Math.floor(a.length / 2), left = mergeSort(a.slice(0, m)), right = mergeSort(a.slice(m)), out = []; let i = 0, j = 0; while (i < left.length && j < right.length) out.push(left[i] <= right[j] ? left[i++] : right[j++]); return out.concat(left.slice(i), right.slice(j)); }\nconsole.log(mergeSort([5, 2, 4, 6, 1, 3]).join(' '));\n", "1 2 3 4 5 6\n"),
    },
    "quicksort": {
        "python": ("Python 3.12", "quick_sort.py", "def quick_sort(a):\n    if len(a) < 2: return a\n    pivot = a[len(a) // 2]\n    return quick_sort([x for x in a if x < pivot]) + [x for x in a if x == pivot] + quick_sort([x for x in a if x > pivot])\nprint(*quick_sort([4, 2, 4, 1, 9, 2, 5]))\n", "1 2 2 4 4 5 9\n"),
        "java": ("Java 21", "QuickSortDemo.java", "import java.util.*;\npublic class QuickSortDemo {\n    static void sort(int[] a,int l,int r){if(l>=r)return;int pivot=a[l+(r-l)/2],i=l,j=r;while(i<=j){while(a[i]<pivot)i++;while(a[j]>pivot)j--;if(i<=j){int t=a[i];a[i++]=a[j];a[j--]=t;}}if(l<j)sort(a,l,j);if(i<r)sort(a,i,r);}\n    public static void main(String[] args){int[]a={4,2,4,1,9,2,5};sort(a,0,a.length-1);System.out.println(String.join(\" \",Arrays.stream(a).mapToObj(String::valueOf).toList()));}\n}\n", "1 2 2 4 4 5 9\n"),
        "cpp": ("C++20", "quick_sort.cpp", "#include <iostream>\n#include <vector>\nvoid sortv(std::vector<int>&a,int l,int r){if(l>=r)return;int p=a[l+(r-l)/2],i=l,j=r;while(i<=j){while(a[i]<p)++i;while(a[j]>p)--j;if(i<=j){std::swap(a[i],a[j]);++i;--j;}}if(l<j)sortv(a,l,j);if(i<r)sortv(a,i,r);}\nint main(){std::vector<int>a{4,2,4,1,9,2,5};sortv(a,0,static_cast<int>(a.size())-1);for(std::size_t i=0;i<a.size();++i)std::cout<<(i?\" \":\"\")<<a[i];std::cout<<'\\n';}\n", "1 2 2 4 4 5 9\n"),
        "javascript": ("Node.js 22", "quick_sort.js", "function quickSort(a) { if (a.length < 2) return a; const pivot = a[Math.floor(a.length / 2)], left = [], equal = [], right = []; for (const value of a) { if (value < pivot) left.push(value); else if (value > pivot) right.push(value); else equal.push(value); } return [...quickSort(left), ...equal, ...quickSort(right)]; }\nconsole.log(quickSort([4, 2, 4, 1, 9, 2, 5]).join(' '));\n", "1 2 2 4 4 5 9\n"),
    },
    "bit-manipulation": {
        "python": ("Python 3.12", "count_set_bits.py", "for value in [0, 7, 8, 15]:\n    print(value.bit_count())\n", "0\n3\n1\n4\n"),
        "java": ("Java 21", "CountSetBitsDemo.java", "public class CountSetBitsDemo { public static void main(String[] args) { for (int value : new int[]{0, 7, 8, 15}) System.out.println(Integer.bitCount(value)); } }\n", "0\n3\n1\n4\n"),
        "cpp": ("C++20", "count_set_bits.cpp", "#include <bit>\n#include <iostream>\nint main(){for(unsigned value:{0u,7u,8u,15u})std::cout<<std::popcount(value)<<'\\n';}\n", "0\n3\n1\n4\n"),
        "javascript": ("Node.js 22", "count_set_bits.js", "for (const value of [0, 7, 8, 15]) { let n = value, count = 0; while (n) { count += n & 1; n >>>= 1; } console.log(count); }\n", "0\n3\n1\n4\n"),
    },
    "dynamic-programming": {
        "python": ("Python 3.12", "minimum_coins.py", "coins, amount = [1, 5, 7], 11\ndp = [0] + [amount + 1] * amount\nfor coin in coins:\n    for value in range(coin, amount + 1):\n        dp[value] = min(dp[value], dp[value - coin] + 1)\nprint(dp[amount] if dp[amount] <= amount else -1)\n", "3\n"),
        "java": ("Java 21", "MinimumCoinsDemo.java", "import java.util.Arrays;\npublic class MinimumCoinsDemo { public static void main(String[] args) { int amount=11; int[] dp=new int[amount+1]; Arrays.fill(dp,amount+1); dp[0]=0; for(int coin:new int[]{1,5,7}) for(int v=coin;v<=amount;v++) dp[v]=Math.min(dp[v],dp[v-coin]+1); System.out.println(dp[amount]<=amount?dp[amount]:-1); } }\n", "3\n"),
        "cpp": ("C++20", "minimum_coins.cpp", "#include <algorithm>\n#include <iostream>\n#include <vector>\nint main(){int amount=11;std::vector<int>dp(amount+1,amount+1);dp[0]=0;for(int coin:{1,5,7})for(int v=coin;v<=amount;++v)dp[v]=std::min(dp[v],dp[v-coin]+1);std::cout<<(dp[amount]<=amount?dp[amount]:-1)<<'\\n';}\n", "3\n"),
        "javascript": ("Node.js 22", "minimum_coins.js", "const amount = 11, coins = [1, 5, 7], dp = Array(amount + 1).fill(amount + 1); dp[0] = 0;\nfor (const coin of coins) for (let value = coin; value <= amount; value++) dp[value] = Math.min(dp[value], dp[value - coin] + 1);\nconsole.log(dp[amount] <= amount ? dp[amount] : -1);\n", "3\n"),
    },
    "heaps-and-priority-queues": {
        "python": ("Python 3.12", "k_largest.py", "import heapq\nvalues, k = [4, 1, 9, 2, 8, 5, 3], 3\nprint(*heapq.nlargest(k, values))\n", "9 8 5\n"),
        "java": ("Java 21", "KLargestDemo.java", "import java.util.*;\npublic class KLargestDemo { public static void main(String[] args) { int[] a={4,1,9,2,8,5,3}; PriorityQueue<Integer> heap=new PriorityQueue<>(Comparator.reverseOrder()); for(int x:a)heap.add(x); for(int i=0;i<3;i++)System.out.print((i==0?\"\":\" \")+heap.remove()); System.out.println(); } }\n", "9 8 5\n"),
        "cpp": ("C++20", "k_largest.cpp", "#include <functional>\n#include <iostream>\n#include <queue>\nint main(){std::priority_queue<int>q;for(int x:{4,1,9,2,8,5,3})q.push(x);for(int i=0;i<3;++i){if(i)std::cout<<' ';std::cout<<q.top();q.pop();}std::cout<<'\\n';}\n", "9 8 5\n"),
        "javascript": ("Node.js 22", "k_largest.js", "const values = [4, 1, 9, 2, 8, 5, 3], k = 3;\nvalues.sort((a, b) => b - a);\nconsole.log(values.slice(0, k).join(' '));\n", "9 8 5\n"),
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
            command = COMMAND[language].format(filename=filename, class_name=Path(filename).stem)
            values = [topic_expr, hx(language), hx(LANGUAGE[language]), hx(version), hx(filename), hx(code), hx(digest), hx("PENDING"), hx("CI_TOOLCHAIN_REQUIRED"), hx(command), "NULL", "NULL", hx("DRAFT")]
            rows.append("INSERT INTO dsa_implementations(topic_id,language_slug,language_name,language_version,filename,code,code_sha256,verification_status,verification_method,verification_command,verified_output,verified_at,status) SELECT " + ",".join(values) + " WHERE EXISTS (SELECT 1 FROM dsa_topics WHERE slug=" + hx(topic) + ") AND NOT EXISTS (SELECT 1 FROM dsa_implementations WHERE topic_id=" + topic_expr + " AND language_slug=" + hx(language) + ");")
    (CONTENT / "implementation-expansion-v18.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    MIGRATION.write_text("\n".join(["-- V18 adds six more DSA implementation topics with four language fixtures each.", "-- Additive and idempotent; all code remains DRAFT and verification remains PENDING.", *rows]) + "\n", encoding="utf-8", newline="\n")
    print(f"Generated {MIGRATION.relative_to(ROOT)}: {manifest['implementationCount']} DRAFT/PENDING examples")


if __name__ == "__main__":
    main()
