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

def bt_dang5_p4_b1_c5_hh6(self):
    # Dạng 5: Phân tích và phân loại sâu tính đối xứng trục của tập chữ cái in hoa (theo B21.pdf)
    g_khong = random.sample(['F', 'G', 'J', 'L', 'N', 'P', 'Q', 'R', 'S', 'Z'], 3)
    g_doc = random.sample(['A', 'M', 'T', 'U', 'V', 'W', 'Y'], 3)
    g_ngang = random.sample(['B', 'C', 'D', 'E'], 2)
    g_hai = random.sample(['H', 'I', 'X'], 2)

    all_letters = g_khong + g_doc + g_ngang + g_hai
    random.shuffle(all_letters)
    day_chu = ', '.join(['$%s$' % c for c in all_letters])

    s_khong = ', '.join(['$%s$' % c for c in sorted(g_khong)])
    s_doc = ', '.join(['$%s$' % c for c in sorted(g_doc)])
    s_ngang = ', '.join(['$%s$' % c for c in sorted(g_ngang)])
    s_hai = ', '.join(['$%s$' % c for c in sorted(g_hai)])
    tong_truc = 3 * 0 + 3 * 1 + 2 * 1 + 2 * 2  # = 9

    noidungcauhoi = (
        'Cho bảng gồm $10$ chữ cái in hoa viết theo nét cân đối đều nhau như sau: %s.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy phân loại $10$ chữ cái trên vào $4$ nhóm: không có trục đối xứng; chỉ có $1$ trục đối xứng thẳng đứng; chỉ có $1$ trục đối xứng nằm ngang; có $2$ trục đối xứng. Từ đó tính tổng số trục đối xứng của cả $10$ chữ cái.\n'
        '\\item Giải thích vì sao các chữ cái thuộc nhóm không có trục đối xứng (chẳng hạn $%s$) không thể gấp đôi sao cho hai phần chồng khít lên nhau.\n'
        '\\item Chọn $2$ chữ cái có trục đối xứng thẳng đứng trong bảng trên (ví dụ $%s$ và $%s$), mô tả ngắn gọn cách gấp đôi tờ giấy để cắt được hai chữ cái đó.\n'
        '\\end{enumEX}'
        % (day_chu, g_khong[0], g_doc[0], g_doc[1])
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Phân loại $10$ chữ cái theo bốn nhóm:\\\\\n'
        '- Nhóm không có trục đối xứng ($0$ trục): %s ($3$ chữ cái).\\\\\n'
        '- Nhóm chỉ có $1$ trục đối xứng thẳng đứng: %s ($3$ chữ cái).\\\\\n'
        '- Nhóm chỉ có $1$ trục đối xứng nằm ngang: %s ($2$ chữ cái).\\\\\n'
        '- Nhóm có $2$ trục đối xứng (vừa thẳng đứng vừa nằm ngang): %s ($2$ chữ cái).\\\\\n'
        'Tổng số trục đối xứng của cả $10$ chữ cái là: $3 \\cdot 0 + 3 \\cdot 1 + 2 \\cdot 1 + 2 \\cdot 2 = %s$ (trục).\n'
        '\\item Đối với các chữ cái như %s, các nét chữ có hướng lệch nhau (chẳng hạn nét đứng ở một phía hoặc hai nét ngang không cân xứng, hoặc đối xứng qua tâm chứ không qua đường thẳng), nên với mọi đường thẳng bất kì, khi gấp theo đường thẳng đó hai phần đều không chồng khít lên nhau.\n'
        '\\item Để cắt chữ cái $%s$ (hoặc $%s$) có trục đối xứng thẳng đứng:\\\\\n'
        '- Gấp đôi mảnh giấy hình chữ nhật dọc theo trục đối xứng thẳng đứng ở chính giữa.\\\\\n'
        '- Vẽ một nửa nét chữ cái $%s$ (hoặc $%s$) tựa vào cạnh nếp gấp.\\\\\n'
        '- Cắt theo đường nét vẽ rồi mở tờ giấy ra, ta thu được trọn vẹn chữ cái cân đối $%s$ (hoặc $%s$).\n'
        '\\end{enumEX}'
        % (s_khong, s_doc, s_ngang, s_hai, tong_truc, s_khong, g_doc[0], g_doc[1], g_doc[0], g_doc[1], g_doc[0], g_doc[1])
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
