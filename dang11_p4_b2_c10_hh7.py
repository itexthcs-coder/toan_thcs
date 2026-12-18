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

def bt_dang11_p4_b2_c10_hh7(self):
    # Dưới: hình hộp W x L x H1 (trong hình H.10.35 kiểu ghép nằm dọc hoặc chồng trên)
    # Làm khối ghép chuẩn: Hình hộp kích thước đáy L x W, cao H1; đặt chồng lên trên 1 lăng trụ đứng tam giác cân có đáy cạnh đáy = W, chiều cao tam giác = h_tam, 2 cạnh bên = c_ben, chiều cao lăng trụ = L
    triples = [(3, 4, 5), (6, 8, 10)]
    half_w, h_tam, c_ben = random.choice(triples)
    W = 2 * half_w
    H1 = random.randint(4, 9)
    L = random.randint(10, 16)
    v_hop = W * H1 * L
    v_lt = Fraction(W * h_tam, 2) * L
    v_tong = v_hop + v_lt
    # Bề mặt ngoài gồm:
    # - Mặt đáy dưới hình hộp: W * L
    # - 2 mặt đứng bên hông (hình chữ nhật H1 * L): 2 * H1 * L
    # - 2 mái nghiêng lăng trụ: 2 * c_ben * L
    # - 2 đầu trước và sau (gồm chữ nhật W*H1 + tam giác 1/2*W*h_tam): 2 * (W * H1 + Fraction(W*h_tam, 2))
    s_ng = W * L + 2 * H1 * L + 2 * c_ben * L + 2 * W * H1 + W * h_tam

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (B) at (2.8,0);\n"
        "\\coordinate (C) at (2.8,1.5);\n"
        "\\coordinate (D) at (0,1.5);\n"
        "\\coordinate (E) at (1.4,2.8);\n"
        "\\coordinate (B1) at (4.6,0.9);\n"
        "\\coordinate (C1) at (4.6,2.4);\n"
        "\\coordinate (E1) at (3.2,3.7);\n"
        "\\coordinate (A1) at (1.8,0.9);\n"
        "\\coordinate (D1) at (1.8,2.4);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--(E)--(D)--cycle (B)--(B1)--(C1)--(C) (E)--(E1)--(C1);\n"
        "\\draw[line width=1pt, dashed] (A)--(A1)--(B1) (A1)--(D1)--(E1) (D)--(D1)--(C1);\n"
        "\\node[below] at (1.4,0) {$%s\\text{ cm}$};\n"
        "\\node[left] at (0,0.75) {$%s\\text{ cm}$};\n"
        "\\node[below right] at (3.8,0.45) {$%s\\text{ cm}$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
        % (str(W), str(H1), str(L))
    )

    noidungcauhoi = (
        """Một mô hình kiến trúc được ghép bởi một hình hộp chữ nhật bên dưới và một hình lăng trụ đứng tam giác bên trên (như hình vẽ). Phần hình hộp chữ nhật có đáy dài $%s\\text{ cm}$, rộng $%s\\text{ cm}$, cao $%s\\text{ cm}$. Phần lăng trụ đứng tam giác có mặt đáy là tam giác cân cạnh đáy $%s\\text{ cm}$, hai cạnh bên bằng $%s\\text{ cm}$, đường cao của tam giác đáy bằng $%s\\text{ cm}$ và đặt dọc suốt chiều dài $%s\\text{ cm}$.
%s
\\begin{enumEX}[a)]{1}
\\item Tính thể tích phần hình hộp chữ nhật, thể tích phần lăng trụ đứng tam giác và tổng thể tích của cả mô hình.
\\item Tính tổng diện tích toàn bộ bề mặt bên ngoài của mô hình (không tính mặt tiếp xúc ở giữa hai khối).
\\end{enumEX}"""
        % (str(L), str(W), str(H1), str(W), str(c_ben), str(h_tam), str(L), tikz)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Thể tích phần hình hộp chữ nhật là:\\\\
$V_{\\text{hộp}} = %s \\cdot %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\\\
Diện tích tam giác đáy của lăng trụ đứng là:\\\\
$S_{\\text{tam giác}} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Thể tích phần hình lăng trụ đứng tam giác là:\\\\
$V_{\\text{lt}} = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\\\
Tổng thể tích của cả mô hình là:\\\\
$V = V_{\\text{hộp}} + V_{\\text{lt}} = %s + %s = %s\\text{ (cm}^3\\text{)}$.
\\item Bề mặt bên ngoài của mô hình gồm:
\\begin{itemize}
\\item Mặt đáy dưới hình chữ nhật: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.
\\item Hai mặt bên đứng của hình hộp: $2 \\cdot (%s \\cdot %s) = %s\\text{ (cm}^2\\text{)}$.
\\item Hai mặt mái nghiêng của lăng trụ đứng: $2 \\cdot (%s \\cdot %s) = %s\\text{ (cm}^2\\text{)}$.
\\item Hai mặt ngũ giác ở đầu trước và đầu sau (mỗi mặt gồm một hình chữ nhật và một tam giác): $2 \\cdot (%s \\cdot %s + %s) = %s\\text{ (cm}^2\\text{)}$.
\\end{itemize}
Tổng diện tích bề mặt bên ngoài của mô hình là:\\\\
$S = %s + %s + %s + %s = %s\\text{ (cm}^2\\text{)}$.
\\end{enumEX}"""
        % (str(L), str(W), str(H1), str(v_hop),
           str(W), str(h_tam), fmt_num(Fraction(W * h_tam, 2)),
           fmt_num(Fraction(W * h_tam, 2)), str(L), fmt_num(v_lt),
           str(v_hop), fmt_num(v_lt), fmt_num(v_tong),
           str(W), str(L), str(W * L),
           str(H1), str(L), str(2 * H1 * L),
           str(c_ben), str(L), str(2 * c_ben * L),
           str(W), str(H1), fmt_num(Fraction(W * h_tam, 2)), str(2 * W * H1 + W * h_tam),
           str(W * L), str(2 * H1 * L), str(2 * c_ben * L), str(2 * W * H1 + W * h_tam), str(s_ng))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
