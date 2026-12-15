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
        if val.numerator < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

def is_square(n):
    if n < 0:
        return False
    r = int(n ** 0.5)
    return r * r == n

def fmt_set(vals):
    return '\\{' + '; '.join(fmt_num(v) for v in vals) + '\\}'

def classify_ev(bools):
    if all(bools):
        return 'biến cố chắc chắn'
    if not any(bools):
        return 'biến cố không thể'
    return 'biến cố ngẫu nhiên'

def bt_dang17_p4_b1_c8_ds7(self):
    # Dạng 17 (Ứng dụng thực tế): Trò chơi hai túi kín rút bi thắng cuộc (có vẽ hình TikZ hai túi)
    win_color = random.choice(['đỏ', 'vàng'])
    tikz = ('\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0) rectangle (2.2,2.2);\n'
            '\\draw[line width=1pt] (3.8,0) rectangle (6.0,2.2);\n'
            '\\node at (1.1,2.5) {Túi $I$};\n'
            '\\node at (4.9,2.5) {Túi $II$};\n'
            '\\fill (0.6,0.7) circle (3pt);\n'
            '\\fill (1.5,0.8) circle (3pt);\n'
            '\\fill (1.1,1.4) circle (3pt);\n'
            '\\node at (1.1,0.25) {Toàn bi đen};\n'
            '\\node at (4.9,1.1) {$?$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}')

    noidungcauhoi = ('Cho hai chiếc túi kín $I$ và $II$ đựng một số viên bi có cùng kích thước, trong đó tất cả các viên bi ở túi $I$ đều có màu đen. Người chơi lấy ngẫu nhiên từ mỗi túi một viên bi và sẽ thắng cuộc nếu trong hai viên bi lấy ra có viên bi màu %s.\n%s\n'
                     'Hỏi trong túi $II$ cần có những viên bi màu gì để biến cố "Người chơi thắng cuộc" là:\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Biến cố chắc chắn?\n'
                     '\\item Biến cố không thể?\n'
                     '\\item Biến cố ngẫu nhiên?\n'
                     '\\end{enumEX}' % (win_color, tikz))

    other_col = 'xanh' if win_color == 'đỏ' else 'đỏ'
    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Vì viên bi lấy ra từ túi $I$ luôn có màu đen (không phải màu %s), nên muốn biến cố thắng cuộc luôn xảy ra thì mọi viên bi ở túi $II$ đều phải có màu %s. Vậy túi $II$ chỉ gồm toàn các viên bi màu %s.\n'
               '\\item Để người chơi không bao giờ thắng cuộc thì túi $II$ không được chứa bất kỳ viên bi màu %s nào. Vậy túi $II$ chỉ gồm các viên bi có màu khác màu %s (chẳng hạn toàn bi đen hoặc bi %s).\n'
               '\\item Để biến cố thắng cuộc là ngẫu nhiên (có thể thắng hoặc không thắng) thì túi $II$ phải vừa có ít nhất một viên bi màu %s, vừa có ít nhất một viên bi khác màu %s (chẳng hạn gồm bi màu %s và bi màu %s).\n'
               '\\end{enumEX}' % (win_color, win_color, win_color, win_color, win_color, other_col, win_color, win_color, win_color, other_col))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
