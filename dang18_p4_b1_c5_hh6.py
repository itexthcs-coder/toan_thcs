# -*- coding: utf-8 -*-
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
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang18_p4_b1_c5_hh6(self):
    # Dạng 18: Bài toán thực tế quy hoạch quảng trường hình vuông có hai lối đi đối xứng trục (TikZ)
    w = random.choice([2, 4])
    c_co = random.choice([8, 10, 12, 14])
    a = 2 * c_co + w
    s_tong = a * a
    s_1_co = c_co * c_co
    s_4_co = 4 * s_1_co
    s_duong_c1 = 2 * a * w - w * w
    s_duong_c2 = s_tong - s_4_co
    p1 = random.choice([120, 150, 180])
    p2 = random.choice([60, 80, 90])
    chi_phi = s_duong_c1 * p1 + s_4_co * p2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\fill[black!15] (0,0) rectangle (3.6,3.6);\n'
        '\\fill[white] (1.5,0) rectangle (2.1,3.6);\n'
        '\\fill[white] (0,1.5) rectangle (3.6,2.1);\n'
        '\\draw[line width=1pt] (0,0) rectangle (3.6,3.6);\n'
        '\\draw[line width=0.8pt] (0,1.5)--(1.5,1.5)--(1.5,0) (2.1,0)--(2.1,1.5)--(3.6,1.5) (3.6,2.1)--(2.1,2.1)--(2.1,3.6) (1.5,3.6)--(1.5,2.1)--(0,2.1);\n'
        '\\draw[line width=0.8pt, dashed] (1.8,-0.3)--(1.8,3.9);\n'
        '\\draw[line width=0.8pt, dashed] (-0.3,1.8)--(3.9,1.8);\n'
        '\\node[left] at (0,1.8) {$%s\\text{ m}$};\n'
        '\\node[below] at (1.8,0) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (w, a)
    )

    noidungcauhoi = (
        'Một quảng trường công viên hình vuông cạnh $%s\\text{ m}$ được thiết kế gồm hai con đường lát đá rộng $%s\\text{ m}$ vuông góc với nhau, chạy dọc theo hai trục đối xứng qua trung điểm các cặp cạnh đối diện, chia phần đất còn lại thành $4$ thảm cỏ hình vuông bằng nhau ở bốn góc (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Toàn bộ mặt bằng quảng trường công viên có bao nhiêu trục đối xứng? Hãy mô tả các trục đối xứng đó.\n'
        '\\item Tính độ dài cạnh mỗi thảm cỏ ở góc, tổng diện tích $4$ thảm cỏ và tính diện tích hai con đường lát đá theo hai cách khác nhau.\n'
        '\\item Biết chi phí lát đá đường đi là $%s$ nghìn đồng/$\\text{m}^2$ và trồng cỏ là $%s$ nghìn đồng/$\\text{m}^2$. Tính tổng kinh phí làm quảng trường đó.\n'
        '\\end{enumEX}'
        % (a, w, tikz, p1, p2)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Toàn bộ mặt bằng quảng trường giữ nguyên cả $4$ trục đối xứng của hình vuông: $2$ đường thẳng đi qua chính giữa hai con đường (nối trung điểm các cặp cạnh đối diện) và $2$ đường thẳng chứa hai đường chéo của hình vuông.\n'
        '\\item Độ dài cạnh mỗi thảm cỏ hình vuông ở góc là: $\\dfrac{%s - %s}{2} = %s\\text{ (m)}$.\\\\\n'
        'Tổng diện tích $4$ thảm cỏ là: $4 \\cdot (%s \\cdot %s) = 4 \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        '\\textbf{Tính diện tích hai con đường lát đá theo hai cách:}\\\\\n'
        '- Cách 1 (cộng diện tích $2$ dải đường rồi trừ phần giao ở tâm): $2 \\cdot (%s \\cdot %s) - %s \\cdot %s = %s - %s = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        '- Cách 2 (diện tích cả quảng trường trừ diện tích $4$ thảm cỏ): $%s \\cdot %s - %s = %s - %s = %s\\text{ (m}^2\\text{)}$.\n'
        '\\item Tổng kinh phí lát đá và trồng cỏ cho quảng trường là: $%s \\cdot %s + %s \\cdot %s = %s + %s = %s$ (nghìn đồng).\n'
        '\\end{enumEX}'
        % (a, w, c_co, c_co, c_co, s_1_co, s_4_co, a, w, w, w, 2 * a * w, w * w, s_duong_c1, a, a, s_4_co, s_tong, s_4_co, s_duong_c2, s_duong_c1, p1, s_4_co, p2, s_duong_c1 * p1, s_4_co * p2, chi_phi)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
