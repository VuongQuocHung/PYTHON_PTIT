for _ in range(int(input())):
    s = input().strip()
    words = s.split()                      
    normalized_words = [w.capitalize() for w in words] 
    result = ' '.join(normalized_words)  
    print(result)
