fn advance(n: i64, x: i64) -> i64 {
    if n == 0 { return x }
    become advance(n - 1, ((x * 1103515245 + 12345) ^ (x >> 8)) & 2147483647)
}
pub fn main() -> i64 {
    println(advance(50_000_000, 42))
    0
}
