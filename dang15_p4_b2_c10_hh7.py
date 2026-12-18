# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def bt_dang15_p4_b2_c10_hh7(self):
    # Bể: L x W x H_be, mực nước h0
    # n khối lăng trụ tam giác vuông: (a, b, h_lt)
    configs = [
        (50, 40, 35, 22, 4, 10, 15, 10),   # 4 * (10*15/2 * 10) = 3000; d_h = 3000/2000 = 1,5 -> h_moi = 23,5 -> cách 11,5
        (60, 50, 40, 28, 5, 12, 10, 15),   # 5 * (12*10/2 * 15) = 4500; d_h = 4500/3000 = 1,5 -> h_moi = 29,5 -> cách 10,5
        (40, 30, 30, 18, 3, 10, 12, 10),   # 3 * (60 * 10) = 1800; d_h = 1800/1200 = 1,5 -> h_moi = 19,5 -> cách 10,5
        (50, 30, 36, 20, 4, 15, 10, 12),   # 4 * (75 * 12) = 3600; d_h = 3600/1500 = 2,4 -> h_moi = 22,4 -> cách 13,6
    ]
    L, W, H_be, h0, n_khoi, a, b, h_lt = random.choice(configs)
    v_1 = Fraction(a * b, 2) * h_lt
    v_tong = n_khoi * v_1
    s_be = L * W
    delta_h = Fraction(v_tong, s_be)
    h_moi = h0 + delta_h
    cach_mieng = H_be - h_moi

    noidungcauhoi = (
        """Một bể kính hình hộp chữ nhật có chiều dài $%s\\text{ cm}$, chiều rộng $%s\\text{ cm}$ và chiều cao $%s\\text{ cm}$. Ban đầu, mực nước trong bể cao $%s\\text{ cm}$. Người ta thả chìm hoàn toàn $%s$ khối kim loại giống hệt nhau có dạng hình lăng trụ đứng tam giác vuông (hai cạnh góc vuông đáy là $%s\\text{ cm}$, $%s\\text{ cm}$ và chiều cao $%s\\text{ cm}$) vào bể nước.
\\begin{enumEX}[a)]{1}
\\item Tính tổng thể tích của $%s$ khối kim loại và độ dâng của mực nước trong bể.
\\item Tính chiều cao mực nước sau khi thả các khối kim loại và cho biết mực nước lúc này còn cách miệng bể bao nhiêu $\\text{cm}$?
\\end{enumEX}"""
        % (str(L), str(W), str(H_be), str(h0), str(n_khoi), str(a), str(b), str(h_lt), str(n_khoi))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Thể tích của một khối kim loại hình lăng trụ đứng tam giác vuông là:\\\\
$V_1 = \\left(\\dfrac{1}{2} \\cdot %s \\cdot %s\\right) \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\\\
Tổng thể tích của $%s$ khối kim loại là:\\\\
$V_{\\text{tổng}} = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\\\
Diện tích đáy của bể hình hộp chữ nhật là: $S_{\\text{bể}} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Vì các khối kim loại chìm hoàn toàn nên thể tích phần nước dâng lên bằng tổng thể tích các khối kim loại, suy ra mực nước dâng thêm là:\\\\
$\\Delta h = \\dfrac{V_{\\text{tổng}}}{S_{\\text{bể}}} = \\dfrac{%s}{%s} = %s\\text{ (cm)}$.
\\item Chiều cao mực nước sau khi thả các khối kim loại là:\\\\
$h_{\\text{mới}} = %s + %s = %s\\text{ (cm)}$.\\\\
Vì $%s\\text{ cm} < %s\\text{ cm}$ nên nước không bị tràn ra ngoài. Mực nước lúc này còn cách miệng bể là:\\\\
$%s - %s = %s\\text{ (cm)}$.
\\end{enumEX}"""
        % (str(a), str(b), str(h_lt), fmt_num(v_1),
           str(n_khoi), str(n_khoi), fmt_num(v_1), fmt_num(v_tong),
           str(L), str(W), str(s_be),
           fmt_num(v_tong), str(s_be), fmt_num(delta_h),
           str(h0), fmt_num(delta_h), fmt_num(h_moi),
           fmt_num(h_moi), str(H_be),
           str(H_be), fmt_num(h_moi), fmt_num(cach_mieng))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
