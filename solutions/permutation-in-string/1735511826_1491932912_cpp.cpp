class Solution {
public:
    bool checkInclusion(string s1, string s2) {
        int window = s1.size();
        unordered_map<char, int> counter, words;

        // Populate the frequency map for s1
        for (char c : s1) {
            counter[c]++;
        }

        int l = 0;
        for (int r = 0; r < s2.size(); ++r) {
            words[s2[r]]++;

            // Shrink the window if its size exceeds 'window'
            if (r - l >= window) {
                // Adjust the left pointer and decrease the frequency
                words[s2[l]]--;
                if (words[s2[l]] == 0) {
                    words.erase(s2[l]); // Remove the character from the map if its count is zero
                }
                l++;
            }

            // Check if the current window matches the target frequency map
            if (words == counter) {
                return true;
            }
        }

        return false;
    }
};
