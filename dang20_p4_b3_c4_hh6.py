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
        s = format((Decimal(val.numerator) / Decimal(val.denominator)).normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val)


def fmt_int(n):
    return format(int(n), ',').replace(',', '\\,')


def pack_essay(noidungcauhoi, loigiai):
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

def bt_dang20_p4_b3_c4_hh6(self):
    w1 = randint(8, 14)
    w2 = randint(10, 16)
    h1 = randint(6, 10)
    h2 = h1 + randint(5, 9)
    w_tong = w1 + w2
    cv = 2 * (w_tong + h2)
    s_hoa = w1 * h1
    s_san = w2 * h2
    s_tong = s_hoa + s_san
    p_san = random.choice([220, 250, 280, 300])
    p_hoa = random.choice([120, 150, 180])
    tien_san = s_san * p_san * 1000
    tien_hoa = s_hoa * p_hoa * 1000
    tong_tien = tien_san + tien_hoa

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,2.4)--(4.2,2.4)--(4.2,0)--(2.0,0)--(2.0,1.2)--(0,1.2)--cycle;\n'
        '\\draw[line width=1pt, dashed] (2.0,1.2)--(2.0,2.4);\n'
        '\\node[left] at (0,1.8) {$%s\\text{ m}$};\n'
        '\\node[below] at (1.0,1.2) {$%s\\text{ m}$};\n'
        '\\node[below] at (3.1,0) {$%s\\text{ m}$};\n'
        '\\node[right] at (4.2,1.2) {$%s\\text{ m}$};\n'
        '\\node at (1.0,1.8) {Bồn hoa};\n'
        '\\node at (3.1,1.2) {Sân chơi};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}' % (h1, w1, w2, h2)
    )

    noidungcauhoi = (
        'Một khu đất công viên có dạng đa giác với các góc vuông và kích thước cho như hình vẽ. '
        'Người ta chia khu đất theo nét đứt thẳng đứng thành hai khu vực hình chữ nhật: khu bên trái trồng bồn hoa, khu bên phải lát đá làm sân chơi. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính chu vi đường bao quanh toàn bộ khu đất công viên và diện tích của mỗi khu vực (bồn hoa, sân chơi).\n'
        '\\item Biết chi phí lát đá sân chơi là $%s\\,000$ đồng/$\\text{m}^2$ và chi phí trồng hoa là $%s\\,000$ đồng/$\\text{m}^2$. Tính tổng kinh phí hoàn thiện khu đất đó.\n'
        '\\end{enumEX}' % (tikz, p_san, p_hoa)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Cạnh trên dài $%s + %s = %s\\text{ (m)}$; cạnh đứng bên trong dài $%s - %s = %s\\text{ (m)}$.\\\\\n'
        'Chu vi đường bao quanh khu đất là: $2 \\cdot (%s + %s) = %s\\text{ (m)}$.\\\\\n'
        '- Diện tích khu bồn hoa là: $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$.\\\\\n'
        '- Diện tích khu sân chơi là: $%s \\cdot %s = %s\\text{ (m}^2\\text{)}$ (tổng diện tích khu đất là $%s\\text{ m}^2$).\n'
        '\\item Kinh phí lát đá sân chơi là: $%s \\cdot %s\\,000 = %s$ (đồng).\\\\\n'
        'Kinh phí trồng bồn hoa là: $%s \\cdot %s\\,000 = %s$ (đồng).\\\\\n'
        'Tổng kinh phí hoàn thiện khu đất là: $%s + %s = %s$ (đồng).\n'
        '\\end{enumEX}'
        % (w1, w2, w_tong, h2, h1, h2 - h1, w_tong, h2, cv, w1, h1, s_hoa, w2, h2, s_san, s_tong,
           s_san, p_san, fmt_int(tien_san), s_hoa, p_hoa, fmt_int(tien_hoa),
           fmt_int(tien_san), fmt_int(tien_hoa), fmt_int(tong_tien))
    )
    return pack_essay(noidungcauhoi, loigiai)
