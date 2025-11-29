
int _gcd(int a, int b){
    if(b == 0){
        return a;
    }
    
    return _gcd(a, a % b);
}