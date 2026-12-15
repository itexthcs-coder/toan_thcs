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

def bt_dang19_p4_b1_c8_ds7(self):
    # Dạng 19 (Ứng dụng thực tế): Phân loại các hiện tượng thực tế trong tự nhiên và lịch dương
    yr = random.choice([2026, 2027, 2028])
    storms = random.choice([5, 6, 7])
    noidungcauhoi = ('Xét $4$ sự kiện thực tế sau đây:\\\\\n'
                     '(1) Mực nước lũ trên sông Hồng trong tháng Bảy sang năm vượt mức báo động $3$;\\\\\n'
                     '(2) Trong năm $%s$, tháng Hai có $31$ ngày;\\\\\n'
                     '(3) Có đúng $%s$ cơn bão đổ bộ vào nước ta trong năm tới;\\\\\n'
                     '(4) Ở điều kiện áp suất chuẩn $1\\text{ atm}$, nước đun đến $100^{\\circ}\\text{C}$ sẽ sôi.\n'
                     '\\begin{enumEX}[a)]{1}\n'
                     '\\item Hãy sắp xếp $4$ biến cố trên thành ba nhóm: biến cố chắc chắn, biến cố không thể, biến cố ngẫu nhiên và giải thích ngắn gọn lý do.\n'
                     '\\item Nêu thêm $1$ ví dụ thực tế về biến cố chắc chắn và $1$ ví dụ thực tế về biến cố ngẫu nhiên trong đời sống hằng ngày.\n'
                     '\\end{enumEX}' % (yr, storms))

    loigiai = ('\\begin{enumEX}[a)]{1}\n'
               '\\item Phân loại các biến cố:\\\\\n'
               '- \\textbf{Biến cố chắc chắn:} (4), vì theo quy luật vật lý ở điều kiện thường, nước luôn sôi khi đun đến $100^{\\circ}\\text{C}$.\\\\\n'
               '- \\textbf{Biến cố không thể:} (2), vì theo lịch dương tháng Hai chỉ có $28$ hoặc $29$ ngày, không bao giờ có $31$ ngày.\\\\\n'
               '- \\textbf{Biến cố ngẫu nhiên:} (1) và (3), vì đây là các hiện tượng thời tiết trong tương lai không thể biết trước chắc chắn có xảy ra hay không.\n'
               '\\item Ví dụ minh họa:\\\\\n'
               '- Biến cố chắc chắn: "Mặt Trời lặn ở phía Tây vào buổi chiều".\\\\\n'
               '- Biến cố ngẫu nhiên: "Ngày mai trời có mưa rào vào buổi chiều".\n'
               '\\end{enumEX}')

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
