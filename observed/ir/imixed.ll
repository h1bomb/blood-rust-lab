define internal fastcc i64 @ichor_fn_advance(i64 %arg_n, i64 %arg_x) nounwind {
entry:
  %loc_n_1 = alloca i64, align 8
  %loc_x_2 = alloca i64, align 8
  store i64 %arg_n, ptr %loc_n_1, align 8
  store i64 %arg_x, ptr %loc_x_2, align 8
  %r3 = load i64, ptr %loc_n_1, align 8
  %r5 = icmp eq i64 %r3, 0
  %r4 = zext i1 %r5 to i64
  %r6 = icmp ne i64 %r4, 0
  br i1 %r6, label %if_t_1, label %if_e_2
if_t_1:
  %r7 = load i64, ptr %loc_x_2, align 8
  ret i64 %r7
if_e_2:
  br label %if_x_3
if_x_3:
  %r8 = load i64, ptr %loc_n_1, align 8
  %r9 = sub i64 %r8, 1
  %r10 = load i64, ptr %loc_x_2, align 8
  %r11 = mul i64 %r10, 1103515245
  %r12 = add i64 %r11, 12345
  %r13 = load i64, ptr %loc_x_2, align 8
  %r14 = ashr i64 %r13, 8
  %r15 = xor i64 %r12, %r14
  %r16 = and i64 %r15, 2147483647
  %r17 = musttail call fastcc i64 @ichor_fn_advance(i64 %r9, i64 %r16)
  ret i64 %r17
}
