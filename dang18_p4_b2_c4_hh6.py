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

def bt_dang18_p4_b2_c4_hh6(self):
    a1 = random.choice([30, 32, 34])
    d = random.choice([4, 6])
    a2 = a1 + d
    a3 = a2 + d
    a4 = a3 + d
    H = random.choice([120, 140, 150, 160])
    tong_ngang = a1 + a2 + a3 + a4
    tong_tru = 2 * H
    tong_1_thang = tong_ngang + tong_tru
    # Chon so thang va gia de tinh theo cm hoac m dep
    so_thang = random.choice([4, 5])
    tong_tat_ca_cm = so_thang * tong_1_thang
    tong_m_dec = (Decimal(str(tong_tat_ca_cm)) / Decimal('100')).normalize()
    tong_m_str = fmt_num(tong_m_dec)
    gia_m = random.choice([50, 60, 80]) # nghin dong / met
    # de tien nguyen nghin dong -> neu tong_m_dec co .2 hoac .5 -> 50, 60, 80 nhan vao deu chia het khi tong_tat_ca_cm chia het 10? Wait: a1+a2+a3+a4 = 4*a1 + 6*d (luon chan). 2*H luon chan. Neu tong_1_thang chia het cho 20 va so_thang=5 -> chia het 100 -> tong_m nguyen! Hoac gia_m = 50 -> luon chan neu phan thap phan la boi cua 0,2!
    tien_dec = tong_m_dec * Decimal(str(gia_m))
    tien_str = fmt_num(tien_dec)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0); \\coordinate (C) at (2.8,0);\n'
        '\\coordinate (B) at (2.3,2.4); \\coordinate (A) at (0.5,2.4);\n'
        '\\draw[line width=1pt] (D)--(A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt] (0.167,0.8)--(2.633,0.8) (0.333,1.6)--(2.467,1.6);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$}; \\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$}; \\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một xưởng mộc đóng các chiếc thang gỗ gồm hai thanh trụ bên bằng nhau $AD = BC = %s\\text{ cm}$ và $4$ thanh ngang song song với nhau tạo thành $3$ khoang hình thang cân (như hình vẽ). Độ dài bốn thanh ngang từ trên xuống dưới lần lượt là $%s\\text{ cm}, %s\\text{ cm}, %s\\text{ cm}$ và $%s\\text{ cm}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nêu hai đặc điểm hình học của khung thang $ABCD$ giúp chiếc thang cân đối và vững chắc.\n'
        '\\item Tính tổng độ dài gỗ cần dùng để đóng một chiếc thang trên (gồm $2$ thanh trụ bên và $4$ thanh ngang, bỏ qua phần đầu mút ghép).\n'
        '\\item Xưởng nhận đơn hàng đóng $%s$ chiếc thang như trên với đơn giá gỗ là $%s\\,000$ đồng/m. Tính tổng chiều dài gỗ cần dùng (đổi ra mét) và tổng tiền mua gỗ.\n'
        '\\end{enumEX}' % (H, a1, a2, a3, a4, tikz, so_thang, gia_m)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khung thang $ABCD$ có dạng hình thang cân nên có hai thanh ngang (hai đáy) song song với nhau và hai thanh trụ bên (hai cạnh bên) có độ dài bằng nhau, đồng thời hai góc kề mỗi thanh ngang bằng nhau, giúp thang cân đối và đứng vững.\n'
        '\\item Tổng độ dài $4$ thanh ngang là: $%s + %s + %s + %s = %s\\text{ (cm)}$.\\\\\n'
        'Tổng độ dài $2$ thanh trụ bên là: $2 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Tổng độ dài gỗ để đóng một chiếc thang là: $%s + %s = %s\\text{ (cm)}$.\n'
        '\\item Tổng độ dài gỗ cho $%s$ chiếc thang là: $%s \\cdot %s = %s\\text{ (cm)} = %s\\text{ m}$.\\\\\n'
        'Tổng số tiền mua gỗ là: $%s \\cdot %s\\,000 = %s\\,000$ (đồng).\n'
        '\\end{enumEX}' % (
            a1, a2, a3, a4, tong_ngang, H, tong_tru, tong_ngang, tong_tru, tong_1_thang,
            so_thang, so_thang, tong_1_thang, tong_tat_ca_cm, tong_m_str,
            tong_m_str, gia_m, tien_str
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
