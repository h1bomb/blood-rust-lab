use std.json
use std.fs
pub fn main() -> i64 with fs.Read {
    let data = fs.read_text("input.json")
    let table = json.parse(data)
    if !table.is_valid() { return 2 }
    println(table.len())
    0
}
