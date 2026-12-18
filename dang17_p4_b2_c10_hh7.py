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

def bt_dang17_p4_b2_c10_hh7(self):
    # Mương hình thang cân: đáy nhỏ b_day, đáy lớn a_mat, sâu h_sau, thành nghiêng c_nghieng, dài L
    configs = [
        (Decimal("1.2"), Decimal("2.8"), Decimal("1.5"), Decimal("1.7"), 20, 120000),
        (Decimal("1.0"), Decimal("2.2"), Decimal("0.8"), Decimal("1.0"), 25, 100000),
        (Decimal("1.4"), Decimal("3.0"), Decimal("1.5"), Decimal("1.7"), 30, 150000),
    ]
    b_day, a_mat, h_sau, c_nghieng, L, gia_dao = random.choice(configs)
    s_day = ((a_mat + b_day) * h_sau) / Decimal(2)
    v_dat = s_day * Decimal(L)
    tien_dao = v_dat * Decimal(gia_dao)
    s_lat = (b_day + Decimal(2) * c_nghieng) * Decimal(L)

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0.8,0);\n"
        "\\coordinate (B) at (2.2,0);\n"
        "\\coordinate (C) at (3.0,1.2);\n"
        "\\coordinate (D) at (0,1.2);\n"
        "\\coordinate (H) at (0.8,1.2);\n"
        "\\coordinate (A1) at (3.4,1.6);\n"
        "\\coordinate (B1) at (4.8,1.6);\n"
        "\\coordinate (C1) at (5.6,2.8);\n"
        "\\coordinate (D1) at (2.6,2.8);\n"
        "\\draw[line width=1pt] (D)--(A)--(B)--(C)--(C1)--(D1)--(D) (D)--(C) (B)--(B1)--(C1);\n"
        "\\draw[line width=1pt, dashed] (A)--(A1)--(B1) (A1)--(D1) (A)--(H);\n"
        "\\node[below] at (1.5,0) {$%s\\text{ m}$};\n"
        "\\node[above] at (1.5,1.2) {$%s\\text{ m}$};\n"
        "\\node[left] at (0.8,0.6) {$%s\\text{ m}$};\n"
        "\\node[below right] at (3.7,0.7) {$%s\\text{ m}$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (fmt_num(b_day), fmt_num(a_mat), fmt_num(h_sau), str(L))
    )

    noidungcauhoi = (
        """Người ta đào một đoạn mương dẫn nước có dạng hình lăng trụ đứng tứ giác (như hình vẽ). Biết đoạn mương dài $%s\\text{ m}$, sâu $%s\\text{ m}$, bề mặt mương rộng $%s\\text{ m}$, đáy mương rộng $%s\\text{ m}$ và độ dài mỗi thành nghiêng hai bên mương là $%s\\text{ m}$.
%s
\\begin{enumEX}[a)]{1}
\\item Tính thể tích đất phải đào lên và số tiền công đào đất, biết chi phí đào mỗi mét khối đất là $%s\\text{ đồng}$.
\\item Người ta dự định lát xi măng phủ kín phần đáy mương và hai thành nghiêng dọc theo chiều dài đoạn mương. Tính diện tích cần lát xi măng đó.
\\end{enumEX}"""
        % (str(L), fmt_num(h_sau), fmt_num(a_mat), fmt_num(b_day), fmt_num(c_nghieng), tikz, str(gia_dao))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Mặt cắt ngang (mặt đáy hình lăng trụ) của đoạn mương là hình thang cân có đáy lớn $%s\\text{ m}$, đáy nhỏ $%s\\text{ m}$ và chiều cao $%s\\text{ m}$.\\\\
Diện tích mặt cắt ngang của đoạn mương là:\\\\
$S_{\\text{đáy}} = \\dfrac{(%s + %s) \\cdot %s}{2} = %s\\text{ (m}^2\\text{)}$.\\\\
Thể tích đất phải đào lên là:\\\\
$V = S_{\\text{đáy}} \\cdot %s = %s \\cdot %s = %s\\text{ (m}^3\\text{)}$.\\\\
Số tiền công đào đất phải trả là:\\\\
$%s \\cdot %s = %s\\text{ (đồng)}$.
\\item Phần cần lát xi măng gồm $3$ mặt chữ nhật đều có chiều dài $%s\\text{ m}$ và chiều rộng lần lượt là đáy mương $%s\\text{ m}$ cùng hai thành nghiêng mỗi bên $%s\\text{ m}$.\\\\
Diện tích cần lát xi măng là:\\\\
$S = (%s + 2 \\cdot %s) \\cdot %s = %s \\cdot %s = %s\\text{ (m}^2\\text{)}$.
\\end{enumEX}"""
        % (fmt_num(a_mat), fmt_num(b_day), fmt_num(h_sau),
           fmt_num(a_mat), fmt_num(b_day), fmt_num(h_sau), fmt_num(s_day),
           str(L), fmt_num(s_day), str(L), fmt_num(v_dat),
           fmt_num(v_dat), str(gia_dao), fmt_num(tien_dao),
           str(L), fmt_num(b_day), fmt_num(c_nghieng),
           fmt_num(b_day), fmt_num(c_nghieng), str(L), fmt_num(b_day + Decimal(2) * c_nghieng), str(L), fmt_num(s_lat))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
