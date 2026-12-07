/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:
    TreeNode* searchBST(TreeNode* root, int val) {
        if((root == nullptr) or (root != nullptr and root->right == nullptr and root->left == nullptr and root->val!= val)) return nullptr;
        if(root->val == val){
            return root;
        }else if(root->val < val){
            TreeNode* next = root->right;
            return searchBST(next, val);
        }else {
            TreeNode* next = root->left;
            return searchBST(next, val);
        }
        
    }
};