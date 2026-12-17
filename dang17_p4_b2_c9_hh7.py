# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    if isinstance(val, (Rational, frac)):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang17_p4_b2_c9_hh7(self):
    h, hm, hn, am, an, cost = random.choice([
        (12, 5, 16, 13, 20, 150),
        (15, 8, 20, 17, 25, 200),
        (20, 15, 21, 25, 29, 120),
    ])
    save_m = an - am
    save_money = save_m * cost
    save_min = am - h

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-2.2,0);\n'
        '\\coordinate (R) at (3.6,0);\n'
        '\\coordinate (M) at (-1.3,0);\n'
        '\\coordinate (H) at (0,0);\n'
        '\\coordinate (K) at (1.3,0);\n'
        '\\coordinate (N) at (2.8,0);\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\draw[line width=1pt] (L)--(R) (A)--(M) (A)--(H) (A)--(N);\n'
        '\\draw[line width=1pt, dashed] (A)--(K);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (K) circle (1pt) node[below] {$K$};\n'
        '\\fill (N) circle (1pt) node[below] {$N$};\n'
        '\\node[above right] at (R) {$d$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một nông trại ở vị trí $A$ cách bờ sông thẳng $d$ một khoảng $AH = %s\\text{ m}$ ($AH \\perp d$ tại $H$). Do vướng công trình tại $H$, chủ trại chọn đặt máy bơm tại một trong hai điểm $M, N$ trên bờ sông nằm về hai phía khác nhau đối với $H$ với $HM = %s\\text{ m}$ và $HN = %s\\text{ m}$. Biết độ dài các đoạn nối là $AM = %s\\text{ m}$ và $AN = %s\\text{ m}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bằng cách lấy điểm $K$ trên tia $HN$ sao cho $HK = HM$, hãy chứng minh không cần đo rằng đặt máy bơm tại $M$ sẽ tốn ít ống dẫn hơn đặt tại $N$ ($AM < AN$).\n'
        '\\item Biết giá mỗi mét ống dẫn là $%s$ nghìn đồng. Hỏi đặt máy bơm tại $M$ tiết kiệm được bao nhiêu nghìn đồng so với đặt tại $N$, và đường ống tại $M$ dài hơn đường ống tối thiểu lý thuyết tại $H$ là bao nhiêu mét?\n'
        '\\end{enumEX}'
        % (h, hm, hn, am, an, tikz, cost)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Xét hai tam giác vuông $\\Delta AHM$ và $\\Delta AHK$ (vuông tại $H$) có $AH$ chung và $HM = HK$, suy ra $\\Delta AHM = \\Delta AHK$ (hai cạnh góc vuông), do đó $AM = AK$.\\\\\n'
        'Trên tia $HN$, vì $HK = HM = %s\\text{ m} < %s\\text{ m} = HN$ nên $K$ nằm giữa $H$ và $N$.\\\\\n'
        'Trong $\\Delta AHK$ vuông tại $H$, $\\widehat{AKH}$ nhọn suy ra góc kề bù $\\widehat{AKN}$ là góc tù. Trong $\\Delta AKN$ tù tại $K$ nên $AK < AN$, suy ra $AM < AN$. Vậy đặt máy bơm tại $M$ tốn ít ống hơn.\n'
        '\\item Đặt máy bơm tại $M$ giúp tiết kiệm số mét ống so với tại $N$ là: $%s - %s = %s\\text{ m}$.\\\\\n'
        'Số tiền tiết kiệm được là: $%s \\cdot %s = %s$ nghìn đồng.\\\\\n'
        'Đường ống tại $M$ dài hơn mức tối thiểu tại $H$ là: $%s - %s = %s\\text{ m}$.\n'
        '\\end{enumEX}'
        % (hm, hn, an, am, save_m, save_m, cost, save_money, am, h, save_min)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
