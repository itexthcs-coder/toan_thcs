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

def bt_dang16_p4_b1_c8_ds7(self):
    # Dạng 16 (Ứng dụng thực tế): Vòng quay may mắn điểm thưởng (có vẽ hình TikZ)
    cut = random.choice([400, 500])
    tikz = ('\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0) circle (2);\n'
            '\\foreach \\ang in {0,60,120,180,240,300} {\n'
            '  \\draw[line width=1pt] (0,0) -- (\\ang:2);\n'
            '}\n'
            '\\fill (0,0) circle (1.5pt);\n'
            '\\draw[line width=1.2pt, ->] (0,2.45) -- (0,2.05);\n'
            '\\node at (30:1.3) {$100$};\n'
            '\\node at (90:1.3) {$200$};\n'
            '\\node at (150:1.3) {$300$};\n'
            '\\node at (210:1.3) {$400$};\n'
            '\\node at (270:1.3) {$500$};\n'
            '\\node at (330:1.3) {$1000$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}')

    noidungcauhoi = ('An tham gia trò chơi \\textit{Vòng quay may mắn} chia thành $6$ ô bằng nhau ghi các điểm thưởng như hình vẽ dưới đây:\n%s\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Khi quay một lần, hãy phân loại và giải thích các biến cố sau:\\\\\n'
                     '- $A$: "An quay vào ô có số điểm lớn hơn $%s$ điểm";\\\\\n'
                     '- $B$: "An quay vào ô có số điểm nhỏ hơn $100$ điểm";\\\\\n'
                     '- $C$: "An quay vào ô có số điểm là số tròn trăm".\n'
                     '\\item Nếu An được quay $2$ lần và cộng tổng số điểm, biến cố "Tổng số điểm An nhận được lớn hơn $2000$ điểm" là loại biến cố nào? Giải thích.\n'
                     '\\end{enumEX}' % (tikz, cut))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Phân loại từng biến cố:\\\\\n'
               '- $A$ là biến cố ngẫu nhiên vì trên vòng quay có ô $1000 > %s$ ($A$ xảy ra) và cũng có ô $100 \\le %s$ ($A$ không xảy ra).\\\\\n'
               '- $B$ là biến cố không thể vì điểm số thấp nhất trên vòng quay là $100$ điểm, không có ô nào nhỏ hơn $100$ điểm.\\\\\n'
               '- $C$ là biến cố chắc chắn vì mọi số điểm $100; 200; 300; 400; 500; 1000$ đều chia hết cho $100$ (đều là số tròn trăm).\n'
               '\\item Tổng điểm lớn nhất sau $2$ lần quay là $1000 + 1000 = 2000$ điểm, không thể vượt quá $2000$ điểm. Vậy biến cố "Tổng số điểm lớn hơn $2000$ điểm" là biến cố không thể.\n'
               '\\end{enumEX}' % (cut, cut))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
