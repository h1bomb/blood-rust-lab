define internal fastcc i64 @ichor_fn_advance(i64 %arg_n, i64 %arg_x) nounwind {
entry:
  %loc_n_1 = alloca i64, align 8
  %loc_x_2 = alloca i64, align 8
  store i64 %arg_n, ptr %loc_n_1, align 8
  store i64 %arg_x, ptr %loc_x_2, align 8
  ; @opt(affine_recurrence_matpow_logn)
  %af_le0 = icmp sle i64 %arg_n, 0
  br i1 %af_le0, label %af_base, label %af_lp
af_base:
  ret i64 %arg_x
af_lp:
  %af_k = phi i64 [ %arg_n, %entry ], [ %af_kn, %af_lp ]
  %af_m00 = phi i64 [ 1, %entry ], [ %af_m00n, %af_lp ]
  %af_m01 = phi i64 [ 0, %entry ], [ %af_m01n, %af_lp ]
  %af_b00 = phi i64 [ 1103515245, %entry ], [ %af_b00n, %af_lp ]
  %af_b01 = phi i64 [ 12345, %entry ], [ %af_b01n, %af_lp ]
  %af_bit = and i64 %af_k, 1
  %af_odd = icmp ne i64 %af_bit, 0
  %af_tm0 = mul i64 %af_m00, %af_b00
  %af_tm0m = and i64 %af_tm0, 2147483647
  %af_tm1a = mul i64 %af_m00, %af_b01
  %af_tm1b = add i64 %af_tm1a, %af_m01
  %af_tm1m = and i64 %af_tm1b, 2147483647
  %af_m00n = select i1 %af_odd, i64 %af_tm0m, i64 %af_m00
  %af_m01n = select i1 %af_odd, i64 %af_tm1m, i64 %af_m01
  %af_tb0 = mul i64 %af_b00, %af_b00
  %af_b00n = and i64 %af_tb0, 2147483647
  %af_tb1a = mul i64 %af_b00, %af_b01
  %af_tb1b = add i64 %af_tb1a, %af_b01
  %af_b01n = and i64 %af_tb1b, 2147483647
  %af_kn = lshr i64 %af_k, 1
  %af_more = icmp ne i64 %af_kn, 0
  br i1 %af_more, label %af_lp, label %af_done
af_done:
  %af_r0 = mul i64 %af_m00n, %arg_x
  %af_r1 = add i64 %af_r0, %af_m01n
  %af_r2 = and i64 %af_r1, 2147483647
  ret i64 %af_r2
}
