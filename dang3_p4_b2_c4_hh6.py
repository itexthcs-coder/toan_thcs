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

def bt_dang3_p4_b2_c4_hh6(self):
    a = random.randint(4, 12)
    b = random.randint(3, a - 1)
    cv_cn = 2 * (a + b)
    cv_thoi = 4 * a

    noidungcauhoi = (
        'Xét bốn hình phẳng đã học trong bài: hình chữ nhật, hình thoi, hình bình hành và hình thang cân.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lập bảng so sánh các tính chất luôn đúng của bốn hình trên theo các tiêu chí: các cạnh đối song song; bốn cạnh bằng nhau; hai đường chéo bằng nhau; hai đường chéo vuông góc; hai đường chéo cắt nhau tại trung điểm của mỗi đường (ghi "Có" hoặc "Không nhất thiết").\n'
        '\\item Từ bảng trên, hãy cho biết hình nào có hai đường chéo cắt nhau tại trung điểm mỗi đường nhưng không nhất thiết bằng nhau và không nhất thiết vuông góc? Hình nào có hai đường chéo bằng nhau nhưng các cạnh bên không song song?\n'
        '\\item Cho một hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ và một hình thoi cạnh $%s\\text{ cm}$. Tính tổng chu vi của hai hình đó.\n'
        '\\end{enumEX}' % (a, b, a)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Bảng so sánh tính chất của bốn hình:\\\\\n'
        '\\begin{center}\n'
        '{\\footnotesize\\setlength{\\tabcolsep}{4pt}\n'
        '\\begin{tabular}{|p{4.2cm}|p{2.4cm}|p{2.3cm}|p{2.5cm}|p{2.6cm}|}\n'
        '\\hline\n'
        'Tính chất luôn đúng & Hình chữ nhật & Hình thoi & Hình bình hành & Hình thang cân \\\\\n'
        '\\hline\n'
        'Các cạnh đối song song & Có & Có & Có & Chỉ hai đáy \\\\\n'
        '\\hline\n'
        'Bốn cạnh bằng nhau & Không nhất thiết & Có & Không nhất thiết & Không nhất thiết \\\\\n'
        '\\hline\n'
        'Hai đường chéo bằng nhau & Có & Không nhất thiết & Không nhất thiết & Có \\\\\n'
        '\\hline\n'
        'Hai đường chéo vuông góc & Không nhất thiết & Có & Không nhất thiết & Không nhất thiết \\\\\n'
        '\\hline\n'
        'Hai đường chéo cắt nhau tại trung điểm & Có & Có & Có & Không \\\\\n'
        '\\hline\n'
        '\\end{tabular}}\n'
        '\\end{center}\n'
        '\\item Hình có hai đường chéo cắt nhau tại trung điểm mỗi đường nhưng nói chung không bằng nhau và không vuông góc là \\textbf{hình bình hành}.\\\\\n'
        'Hình có hai đường chéo bằng nhau nhưng hai cạnh bên không song song là \\textbf{hình thang cân}.\n'
        '\\item Chu vi hình chữ nhật là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\\n'
        'Chu vi hình thoi là: $4 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Tổng chu vi hai hình là: $%s + %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}' % (a, b, cv_cn, a, cv_thoi, cv_cn, cv_thoi, cv_cn + cv_thoi)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
