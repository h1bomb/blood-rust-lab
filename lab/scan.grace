use std.fs
use std.str
pub fn main() -> i64 with fs.Read {
    let data = fs.read_text("events.log")
    let n = str.len(data)
    var i: i64 = 0
    var start: i64 = 0
    var line: i64 = 1
    var hits: i64 = 0
    var total: i64 = 0
    while i < n {
        if i == start && i + 6 <= n {
            if str.byte_at(data, i + 0) == 69 && str.byte_at(data, i + 1) == 82 && str.byte_at(data, i + 2) == 82 && str.byte_at(data, i + 3) == 79 && str.byte_at(data, i + 4) == 82 && str.byte_at(data, i + 5) == 32 {
                hits += 1
                total += line
            }
        }
        if str.byte_at(data, i) == 10 {
            line += 1
            start = i + 1
        }
        i += 1
    }
    println(hits)
    println(total)
    0
}
