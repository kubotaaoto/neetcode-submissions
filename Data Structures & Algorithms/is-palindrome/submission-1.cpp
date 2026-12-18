#include <cctype>

class Solution {
public:
    bool isPalindrome(string s) {
        int a = 0;
        int b = s.length() - 1;
        //char front = s[a];
        //char back = s[b];
        while(a < b){
            while(a < b && !isalnum(s[a])){ // shouldve been 'while'
                a++;            // what if the space was multiple
            }
            while(a < b && !isalnum(s[b])){
                b--;
            }
            if(std::tolower(s[a]) != std::tolower(s[b])){
                return false;
            }
            a++;
            b--;
            
        }
        return true;
    }
};
