define fastcc i64 @grace_fn_advance(i64 %arg.0, i64 %arg.1) {
entry:
  %t0 = alloca i64
  %t1 = alloca i64
  store i64 %arg.0, ptr %t0
  store i64 %arg.1, ptr %t1
  %t2 = call i64 @grace_opt_affine_pow(i64 %arg.0, i64 %arg.1, i64 1103515245, i64 12345, i64 2147483647)
  ret i64 %t2
}
