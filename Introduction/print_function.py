# Check karna ki script directly run ho rahi hai ya import ki gayi hai
if __name__ == '__main__':
    # User se standard input (STDIN) ke zariye ek integer 'n' lena
    n = int(input())
    
    # 1 se lekar n tak (n+1 exclude hota hai) loop chalana
    for i in range(1, n + 1):
        # Har number ko print karna; end="" lagane se default new line ki jagah
        # saare numbers bina kisi space ke ek hi line mein print honge
        print(i, end="")
