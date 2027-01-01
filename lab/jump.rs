fn main() {
    // Compose x -> a*x+b modulo 2^31 by repeated squaring.
    let mut x = 42i64;
    let (mut n, mut a, mut b) = (50_000_000i64, 1103515245i64, 12345i64);
    let mask = 2147483647i64;
    while n > 0 {
        if n & 1 == 1 { x = (a*x + b) & mask; }
        b = ((a+1)*b) & mask;
        a = (a*a) & mask;
        n >>= 1;
    }
    println!("{x}");
}
