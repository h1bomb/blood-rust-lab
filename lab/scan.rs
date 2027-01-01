fn main() {
    let data=std::fs::read("events.log").unwrap();
    let n=data.len();
    let (mut i,mut start,mut line,mut hits,mut total)=(0usize,0usize,1u64,0u64,0u64);
    while i<n {
        if i==start && i+6<=n && data[i]==69 && data[i+1]==82 && data[i+2]==82 && data[i+3]==79 && data[i+4]==82 && data[i+5]==32 {
            hits+=1;
            total+=line;
        }
        if data[i]==10 {line+=1; start=i+1;}
        i+=1;
    }
    println!("{hits}\n{total}");
}
