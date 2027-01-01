define fastcc i64 @grace_fn_advance(i64 %arg.0, i64 %arg.1) {
entry:
  %t0 = alloca i64
  %t1 = alloca i64
  %t6 = alloca i64
  store i64 %arg.0, ptr %t0
  store i64 %arg.1, ptr %t1
  %t2 = load i64, ptr %t0
  %t3 = icmp eq i64 %t2, 0
  %t4 = zext i1 %t3 to i64
  %t5 = icmp ne i64 %t4, 0
  store i64 0, ptr %t6
  br i1 %t5, label %if.then.0, label %if.else.1
if.then.0:
  %t7 = load i64, ptr %t1
  ret i64 %t7
if.else.1:
  br label %if.end.2
if.end.2:
  %t8 = load i64, ptr %t6
  %t9 = load i64, ptr %t0
  %t10 = sub i64 %t9, 1
  %t11 = load i64, ptr %t1
  %t12 = mul i64 %t11, 1103515245
  %t13 = add i64 %t12, 12345
  %t14 = and i64 %t13, 2147483647
  %t15 = musttail call fastcc i64 @grace_fn_advance(i64 %t10, i64 %t14)
  ret i64 %t15
}
