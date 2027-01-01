class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s: string, t: string): boolean {
        if (s.length !== t.length) return false;

        const sCharCount = new Map<string, number>();
        const tCharCount = new Map<string, number>();

        for (const char of s) {
            sCharCount.set(char, (sCharCount.get(char) ?? 0) + 1);
        }

        for (const char of t) {
            tCharCount.set(char, (tCharCount.get(char) ?? 0) + 1);
        }

        if (sCharCount.size !== tCharCount.size) return false;

        for (const [char, count] of sCharCount) {
            if (tCharCount.get(char) !== count) return false;
        }

        return true;
    }
}
