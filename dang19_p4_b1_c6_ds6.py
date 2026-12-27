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

def bt_dang19_p4_b1_c6_ds6(self):
    # Dạng 19: Bài toán thực tế quản lí quỹ lớp và bổ sung quỹ để đạt tỉ lệ phân số mục tiêu
    tong = random.choice([600, 720, 800, 900, 1000])
    chi_vannghe = random.choice([150, 180, 200, 240])
    chi_hoctap = random.choice([120, 150, 160, 180])
    while chi_vannghe + chi_hoctap >= tong:
        chi_vannghe = 180
        chi_hoctap = 120
    tuthien = tong - chi_vannghe - chi_hoctap

    f_vn = Fraction(chi_vannghe, tong)
    f_ht = Fraction(chi_hoctap, tong)
    f_tt = Fraction(tuthien, tong)

    # Bo sung them m nghin vao quy tu thien + tong quy de tuthien / tong_new = p/q
    p, q = random.choice([(3, 5), (3, 4), (4, 5)])
    # (tuthien + m)/(tong + m) = p/q -> q*tuthien + q*m = p*tong + p*m -> (q-p)*m = p*tong - q*tuthien
    # De m nguyen duong, chi can chon (p, q) sao cho p/q > f_tt va chia het cho (q - p):
    # Don gian nhat: (q - p) = 1 (tuc (3,4) hoac (4,5)) thi LUON chia het!
    p, q = random.choice([(3, 4), (4, 5)])
    while Fraction(p, q) <= f_tt:
        p, q = 4, 5
    m_add = (p * tong - q * tuthien) // (q - p)

    noidungcauhoi = (
        'Quỹ lớp $6B$ có tổng cộng $%s$ nghìn đồng. Lớp dùng $%s$ nghìn đồng cho hoạt động văn nghệ, $%s$ nghìn đồng mua đồ dùng học tập và toàn bộ số tiền còn lại để ủng hộ từ thiện.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số tiền ủng hộ từ thiện và biểu diễn mỗi khoản tiền (văn nghệ, đồ dùng học tập, từ thiện) chiếm bao nhiêu phần quỹ lớp dưới dạng phân số tối giản.\n'
        '\\item Lớp $6B$ muốn vận động quyên góp thêm $m$ nghìn đồng bỏ toàn bộ vào khoản ủng hộ từ thiện sao cho số tiền ủng hộ từ thiện chiếm đúng $\\dfrac{%s}{%s}$ tổng số quỹ mới. Tìm giá trị của $m$.\n'
        '\\end{enumEX}'
        % (tong, chi_vannghe, chi_hoctap, p, q)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số tiền ủng hộ từ thiện là: $%s - %s - %s = %s$ (nghìn đồng).\\\\\n'
        'Biểu diễn các khoản dưới dạng phân số tối giản so với tổng quỹ:\\\\\n'
        '- Văn nghệ: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ tổng quỹ.\\\\\n'
        '- Đồ dùng học tập: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ tổng quỹ.\\\\\n'
        '- Từ thiện: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ tổng quỹ.\n'
        '\\item Khi quyên góp thêm $m$ nghìn đồng ($m \\in \\mathbb{N}^*$) vào khoản từ thiện, số tiền từ thiện mới là $%s + m$ và tổng quỹ mới là $%s + m$.\\\\\n'
        'Theo bài ra: $\\dfrac{%s + m}{%s + m} = \\dfrac{%s}{%s}$.\\\\\n'
        'Nhân chéo: $%s(%s + m) = %s(%s + m) \\Rightarrow %s + %sm = %s + %sm \\Rightarrow m = %s - %s = %s$ (nghìn đồng).\\\\\n'
        'Vậy cần quyên góp thêm $%s$ nghìn đồng.\n'
        '\\end{enumEX}'
        % (tong, chi_vannghe, chi_hoctap, tuthien, chi_vannghe, tong, f_vn.numerator, f_vn.denominator, chi_hoctap, tong, f_ht.numerator, f_ht.denominator, tuthien, tong, f_tt.numerator, f_tt.denominator, tuthien, tong, tuthien, tong, p, q, q, tuthien, p, tong, q * tuthien, q, p * tong, p, p * tong, q * tuthien, m_add, m_add)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
