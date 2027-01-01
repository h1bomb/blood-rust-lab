use std::{fs, process};
fn main() {
    let v = fs::read("input.json").unwrap();
    let n = if std::env::args().nth(1).is_some() {
        let Ok(items) = serde_json::from_slice::<Vec<serde::de::IgnoredAny>>(&v) else {process::exit(2)};
        items.len()
    } else {
        let Ok(items) = serde_json::from_slice::<Vec<serde_json::Value>>(&v) else {process::exit(2)};
        items.len()
    };
    println!("{n}");
}
