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

def bt_dang2_p4_b2_c10_hh7(self):
    triples = [(6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15)]
    a, b, c = random.choice(triples)
    h = random.randint(10, 18)
    s1 = a * h
    s2 = b * h
    s3 = c * h
    sxq = s1 + s2 + s3
    chu_vi = a + b + c
    s_day = Fraction(a * b, 2)
    v = s_day * h

    tikz = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\draw[line width=1pt] (0,0)--(6.2,0)--(6.2,2.4)--(0,2.4)--cycle;\n"
        "\\draw[line width=1pt] (1.6,0)--(1.6,2.4) (3.8,0)--(3.8,2.4);\n"
        "\\draw[line width=1pt] (0,2.4)--(0.9,3.5)--(1.6,2.4);\n"
        "\\draw[line width=1pt] (0,0)--(0.9,-1.1)--(1.6,0);\n"
        "\\node at (0.8,1.2) {$(1)$};\n"
        "\\node at (2.7,1.2) {$(2)$};\n"
        "\\node at (5.0,1.2) {$(3)$};\n"
        "\\node[below] at (0.8,0) {$a$};\n"
        "\\node[below] at (2.7,0) {$b$};\n"
        "\\node[below] at (5.0,0) {$c$};\n"
        "\\node[right] at (6.2,1.2) {$h$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        """Hình vẽ dưới đây là hình khai triển của một hình lăng trụ đứng có đáy là tam giác vuông với hai cạnh góc vuông $a = %s\\text{ cm}$, $b = %s\\text{ cm}$, cạnh huyền $c = %s\\text{ cm}$ và chiều cao $h = %s\\text{ cm}$.
%s
\\begin{enumEX}[a)]{1}
\\item Tính diện tích từng hình chữ nhật $(1)$, $(2)$, $(3)$ rồi suy ra diện tích xung quanh bằng cách cộng ba diện tích đó.
\\item Tính diện tích xung quanh bằng công thức $S_{\\text{xq}} = C \\cdot h$ để đối chiếu kết quả, sau đó tính thể tích của hình lăng trụ đứng tạo thành.
\\end{enumEX}"""
        % (str(a), str(b), str(c), str(h), tikz)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Ba mặt bên tương ứng với ba hình chữ nhật $(1)$, $(2)$, $(3)$ đều có chiều cao $h = %s\\text{ cm}$ và chiều rộng lần lượt là $a = %s\\text{ cm}$, $b = %s\\text{ cm}$, $c = %s\\text{ cm}$:\\\\
Diện tích hình chữ nhật $(1)$ là: $S_1 = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Diện tích hình chữ nhật $(2)$ là: $S_2 = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Diện tích hình chữ nhật $(3)$ là: $S_3 = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Tổng diện tích ba hình chữ nhật là: $S_{\\text{xq}} = S_1 + S_2 + S_3 = %s + %s + %s = %s\\text{ (cm}^2\\text{)}$.
\\item Chu vi một mặt đáy của hình lăng trụ là: $C = %s + %s + %s = %s\\text{ (cm)}$.\\\\
Áp dụng công thức diện tích xung quanh: $S_{\\text{xq}} = C \\cdot h = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$ (khớp hoàn toàn với câu a).\\\\
Diện tích tam giác vuông đáy là: $S_{\\text{đáy}} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\
Thể tích của hình lăng trụ đứng tạo thành là:\\\\
$V = S_{\\text{đáy}} \\cdot h = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.
\\end{enumEX}"""
        % (str(h), str(a), str(b), str(c), str(a), str(h), str(s1), str(b), str(h), str(s2), str(c), str(h), str(s3),
           str(s1), str(s2), str(s3), str(sxq),
           str(a), str(b), str(c), str(chu_vi), str(chu_vi), str(h), str(sxq),
           str(a), str(b), fmt_num(s_day), fmt_num(s_day), str(h), fmt_num(v))
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
