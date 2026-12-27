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

def bt_dang15_p4_b1_c5_hh6(self):
    # Dạng 15: So sánh hình chữ nhật và hình thoi có cùng chu vi (trục đối xứng, tìm cạnh, so sánh diện tích)
    # Chu vi P chia het cho 4 (nhieu bo so), hieu AB - BC = h chan
    canh_thoi = random.choice([8, 10, 12, 14])
    p = 4 * canh_thoi
    nua_p = 2 * canh_thoi
    h = random.choice([2, 4, 6])
    ab = (nua_p + h) // 2
    bc = nua_p - ab
    d1 = canh_thoi + 2
    d2 = canh_thoi - 2
    # Chu y d1, d2 chan vi canh_thoi chan! Dien tich hinh thoi = d1*d2/2
    dt_hcn = ab * bc
    dt_thoi = (d1 * d2) // 2
    hieu_dt = abs(dt_hcn - dt_thoi)
    if dt_hcn > dt_thoi:
        kl_so_sanh = 'Diện tích hình chữ nhật $ABCD$ lớn hơn diện tích hình thoi $MNPQ$ là $%s - %s = %s\\text{ (cm}^2\\text{)}$.' % (dt_hcn, dt_thoi, hieu_dt)
    elif dt_thoi > dt_hcn:
        kl_so_sanh = 'Diện tích hình thoi $MNPQ$ lớn hơn diện tích hình chữ nhật $ABCD$ là $%s - %s = %s\\text{ (cm}^2\\text{)}$.' % (dt_thoi, dt_hcn, hieu_dt)
    else:
        kl_so_sanh = 'Diện tích hình chữ nhật $ABCD$ và diện tích hình thoi $MNPQ$ bằng nhau (cùng bằng $%s\\text{ cm}^2$).' % (dt_hcn)

    noidungcauhoi = (
        'Cho hình chữ nhật $ABCD$ ($AB > BC$) và hình thoi $MNPQ$ (hai đường chéo có độ dài khác nhau) có chu vi bằng nhau và cùng bằng $%s\\text{ cm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item So sánh số trục đối xứng và nêu sự khác nhau về vị trí các trục đối xứng của hình chữ nhật $ABCD$ và hình thoi $MNPQ$.\n'
        '\\item Biết chiều dài $AB$ hơn chiều rộng $BC$ là $%s\\text{ cm}$. Tính độ dài các cạnh của hình chữ nhật $ABCD$ và độ dài cạnh của hình thoi $MNPQ$.\n'
        '\\item Giả sử hai đường chéo của hình thoi $MNPQ$ dài $%s\\text{ cm}$ và $%s\\text{ cm}$. Tính và so sánh diện tích của hai hình trên.\n'
        '\\end{enumEX}'
        % (p, h, d1, d2)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Cả hình chữ nhật $ABCD$ ($AB > BC$) và hình thoi $MNPQ$ (hai đường chéo khác nhau) đều có đúng $2$ trục đối xứng.\\\\\n'
        'Sự khác nhau về vị trí trục đối xứng:\\\\- Hai trục đối xứng của hình chữ nhật là hai đường thẳng đi qua trung điểm các cặp cạnh đối diện (không phải đường chéo).\\\\- Hai trục đối xứng của hình thoi là hai đường thẳng chứa hai đường chéo $MP$ và $NQ$ (không phải đường nối trung điểm cạnh đối).\n'
        '\\item Nửa chu vi của hình chữ nhật $ABCD$ là: $%s : 2 = %s\\text{ (cm)}$.\\\\\n'
        'Chiều dài hình chữ nhật là: $AB = (%s + %s) : 2 = %s\\text{ (cm)}$.\\\\\n'
        'Chiều rộng hình chữ nhật là: $BC = %s - %s = %s\\text{ (cm)}$.\\\\\n'
        'Độ dài cạnh của hình thoi $MNPQ$ là: $%s : 4 = %s\\text{ (cm)}$.\n'
        '\\item Diện tích hình chữ nhật $ABCD$ là: $S_{ABCD} = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích hình thoi $MNPQ$ là: $S_{MNPQ} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '%s\n'
        '\\end{enumEX}'
        % (p, nua_p, nua_p, h, ab, nua_p, ab, bc, p, canh_thoi, ab, bc, dt_hcn, d1, d2, dt_thoi, kl_so_sanh)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
