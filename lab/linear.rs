fn main() { let mut x=42i64; for _ in 0..50_000_000 {x = (x * 1103515245 + 12345) & 2147483647;} println!("{x}"); }
