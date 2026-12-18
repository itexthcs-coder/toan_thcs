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

def bt_dang19_p4_b2_c10_hh7(self):
    # Kích thước như H.10.30: dài L, rộng W, nông d1, chỗ sâu thêm d2 (tổng sâu d1+d2), đáy phần nghiêng dài L_ng
    # Chọn bộ số sao cho V_be chia hết cho lưu lượng (m3/h)
    configs = [
        (25, 10, 2, 2, 7, 20),   # V_hop = 25*10*2 = 500; V_lt = (7*2/2)*10 = 70; V = 570; luu luong 30 -> 19h (dùng 30)
        (20, 10, 2, 2, 6, 20),   # V_hop = 400; V_lt = 60; V = 460; Q = 20 -> 23h
        (24, 12, 2, 2, 8, 24),   # V_hop = 576; V_lt = 96; V = 672; Q = 24 -> 28h
        (25, 8, 2, 3, 6, 25),    # V_hop = 400; V_lt = 72; V = 472; Q = 16? chọn (25, 10, 2, 2, 7, 30)
    ]
    configs = [
        (25, 10, 2, 2, 7, 30),
        (20, 10, 2, 2, 6, 20),
        (24, 12, 2, 2, 8, 24),
        (30, 10, 2, 2, 8, 25),
    ]
    L, W, d1, d2, L_ng, Q = random.choice(configs)
    v_hop = L * W * d1
    s_tam = Fraction(L_ng * d2, 2)
    v_lt = s_tam * W
    v_tong = v_hop + v_lt
    v_lit = v_tong * 1000
    tgian = Fraction(v_tong, Q)

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,1.2);\n"
        "\\coordinate (B) at (5.0,1.2);\n"
        "\\coordinate (C) at (6.4,2.2);\n"
        "\\coordinate (D) at (1.4,2.2);\n"
        "\\coordinate (E) at (0,0.4);\n"
        "\\coordinate (F) at (1.8,0.4);\n"
        "\\coordinate (G) at (5.0,0.4);\n"
        "\\coordinate (E0) at (0,-0.4);\n"
        "\\coordinate (H) at (6.4,1.4);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(E0)--(F)--(G)--(B) (B)--(H)--(C);\n"
        "\\draw[line width=1pt, dashed] (E)--(F) (D)--(1.4,1.4)--(H) (E0)--(1.4,0.6);\n"
        "\\node[above] at (3.9,2.2) {$%s\\text{ m}$};\n"
        "\\node[above left] at (0.7,1.7) {$%s\\text{ m}$};\n"
        "\\node[right] at (6.4,1.8) {$%s\\text{ m}$};\n"
        "\\node[left] at (0,0.4) {$%s\\text{ m}$};\n"
        "\\node[below] at (0.9,-0.4) {$%s\\text{ m}$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (str(L), str(W), str(d1), str(d1 + d2), str(L_ng))
    )

    noidungcauhoi = (
        """Một bể bơi có hình dạng được ghép bởi một hình hộp chữ nhật bên trên và một hình lăng trụ đứng tam giác vuông bên dưới với kích thước như hình vẽ: chiều dài $%s\\text{ m}$, chiều rộng $%s\\text{ m}$, phần hình hộp chữ nhật sâu $%s\\text{ m}$; phần đáy sâu bên dưới dạng lăng trụ đứng tam giác vuông có hai cạnh góc vuông là $%s\\text{ m}$ và $%s\\text{ m}$ (tổng độ sâu tối đa ở đầu sâu là $%s\\text{ m}$).
%s
\\begin{enumEX}[a)]{1}
\\item Khi bể bơi đầy ắp nước, bể chứa bao nhiêu mét khối nước (tức bao nhiêu lít nước, bỏ qua độ dày thành bể)?
\\item Nếu dùng một máy bơm có công suất bơm được $%s\\text{ m}^3$ nước mỗi giờ thì sau bao lâu bể sẽ đầy nước (tính từ lúc bể cạn)?
\\end{enumEX}"""
        % (str(L), str(W), str(d1), str(L_ng), str(d2), str(d1 + d2), tikz, str(Q))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Thể tích phần bể hình hộp chữ nhật bên trên là:\\\\
$V_{\\text{hộp}} = %s \\cdot %s \\cdot %s = %s\\text{ (m}^3\\text{)}$.\\\\
Phần bể bên dưới là hình lăng trụ đứng tam giác vuông có chiều cao lăng trụ là chiều rộng bể $%s\\text{ m}$ và tam giác đáy có hai cạnh góc vuông là $%s\\text{ m}$ và $%s\\text{ m}$.\\\\
Diện tích đáy tam giác của lăng trụ là: $S_{\\text{đáy}} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\
Thể tích phần bể hình lăng trụ đứng là: $V_{\\text{lt}} = %s \\cdot %s = %s\\text{ (m}^3\\text{)}$.\\\\
Tổng dung tích của bể bơi là: $V = V_{\\text{hộp}} + V_{\\text{lt}} = %s + %s = %s\\text{ (m}^3\\text{)}$.\\\\
Đổi sang lít ($1\\text{ m}^3 = 1\\,000\\text{ lít}$): $%s\\text{ m}^3 = %s\\text{ lít}$.
\\item Thời gian máy bơm bơm đầy bể nước là:\\\\
$t = \\dfrac{%s}{%s} = %s\\text{ (giờ)}$.
\\end{enumEX}"""
        % (str(L), str(W), str(d1), str(v_hop),
           str(W), str(L_ng), str(d2),
           str(L_ng), str(d2), fmt_num(s_tam),
           fmt_num(s_tam), str(W), fmt_num(v_lt),
           str(v_hop), fmt_num(v_lt), fmt_num(v_tong),
           fmt_num(v_tong), fmt_num(v_lit),
           fmt_num(v_tong), str(Q), fmt_num(tgian))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
