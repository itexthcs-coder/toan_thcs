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

def fmt_set(vals):
    return '\\{' + '; '.join(fmt_num(v) for v in vals) + '\\}'

def bt_dang3_p4_b2_c8_ds7(self):
    # Dạng 3: Gieo đồng thời hai con xúc xắc cân đối - xác suất 0, 1 và tính đồng khả năng
    s_imp = random.choice([1, 13, 14])
    p_imp = random.choice([7, 11, 37, 40])
    noidungcauhoi = ('Bạn An và bạn Bình mỗi người gieo một con xúc xắc cân đối ($6$ mặt từ $1$ đến $6$ chấm).\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Tìm xác suất của các biến cố sau và giải thích:\\\\\n'
                     '- $M$: "Tổng số chấm xuất hiện trên hai con xúc xắc lớn hơn $1$";\\\\\n'
                     '- $N$: "Tổng số chấm xuất hiện trên hai con xúc xắc bằng $%s$";\\\\\n'
                     '- $P$: "Tích số chấm xuất hiện trên hai con xúc xắc bằng $%s$".\n'
                     '\\item Hai biến cố $E$: "Số chấm của An lớn hơn số chấm của Bình" và $F$: "Số chấm của Bình lớn hơn số chấm của An" có đồng khả năng không? Vì sao?\n'
                     '\\end{enumEX}' % (s_imp, p_imp))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Tính xác suất từng biến cố:\\\\\n'
               '- Biến cố $M$ là biến cố chắc chắn vì tổng số chấm nhỏ nhất là $1 + 1 = 2 > 1$, suy ra $P(M) = 1$.\\\\\n'
               '- Biến cố $N$ là biến cố không thể vì tổng số chấm chỉ nhận giá trị từ $2$ đến $12$, không bao giờ bằng $%s$, suy ra $P(N) = 0$.\\\\\n'
               '- Biến cố $P$ là biến cố không thể vì tích số chấm từ hai mặt $1..6$ không thể bằng $%s$, suy ra $P(P) = 0$.\n'
               '\\item Hai biến cố $E$ và $F$ là \\textbf{đồng khả năng} vì hai con xúc xắc đều cân đối và vai trò của An và Bình hoàn toàn như nhau nên khả năng An lớn điểm hơn Bình đúng bằng khả năng Bình lớn điểm hơn An.\n'
               '\\end{enumEX}' % (s_imp, p_imp))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
