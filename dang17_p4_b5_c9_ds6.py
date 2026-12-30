import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang17_p4_b5_c9_ds6(self):
    colors = ['Đ', 'X', 'V']
    while True:
        nx, nd, nv = random.randint(4, 6), random.randint(3, 5), random.randint(2, 4)
        p1, p2, p3 = random.choice([(3, 1, 0), (4, 2, -1), (3, 2, 1)])
        an = [random.choice(colors) for _ in range(10)]
        bi = [random.choice(colors) for _ in range(10)]
        sa = p1 * an.count('Đ') + p2 * an.count('X') + p3 * an.count('V')
        sb = p1 * bi.count('Đ') + p2 * bi.count('X') + p3 * bi.count('V')
        if sa != sb and an.count('V') >= 1 and bi.count('V') >= 1:
            break
    win_str = '“An thắng” xảy ra và sự kiện “Bình thắng” không xảy ra' if sa > sb else '“Bình thắng” xảy ra và sự kiện “An thắng” không xảy ra'
    an_tex = ' '.join('$\\text{Đ}$' if c == 'Đ' else c for c in an)
    bi_tex = ' '.join('$\\text{Đ}$' if c == 'Đ' else c for c in bi)
    noidungcauhoi = (
        'Một hộp kín đựng $%d$ viên bi màu xanh ($X$), $%d$ viên bi màu đỏ ($\\text{Đ}$) và $%d$ viên bi màu vàng ($V$) có cùng kích thước. '
        'An và Bình lần lượt lấy ngẫu nhiên $1$ viên bi, xem màu rồi trả lại vào hộp qua $10$ lượt chơi. '
        'Luật tính điểm: mỗi lần lấy được bi $\\text{Đ}$ được $%d$ điểm, bi $X$ được $%d$ điểm, bi $V$ được $%d$ điểm. Kết quả $10$ lượt:\\\\\n'
        'An: %s\\\\\n'
        'Bình: %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê các kết quả có thể về màu sắc mỗi lần lấy bi. Sự kiện “Lấy được viên bi màu trắng” có bao giờ xảy ra không?\n'
        '\\item Tính số bi mỗi màu và tổng số điểm của từng bạn sau $10$ lượt, từ đó kết luận sự kiện “An thắng” hay “Bình thắng” xảy ra.\n'
        '\\item Nếu bỏ toàn bộ các viên bi màu vàng ($V$) ra khỏi hộp trước khi chơi thì tập hợp các kết quả có thể về màu sắc ở mỗi lần lấy thay đổi như thế nào?\n'
        '\\end{enumEX}'
    ) % (nx, nd, nv, p1, p2, p3, an_tex, bi_tex)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Mỗi lần lấy bi có $3$ kết quả có thể về màu sắc là: màu xanh ($X$), màu đỏ ($\\text{Đ}$) và màu vàng ($V$).\\\\\n'
        'Trong hộp không có viên bi nào màu trắng nên sự kiện “Lấy được viên bi màu trắng” không bao giờ xảy ra.\n'
        '\\item Thống kê số lượng và tính điểm:\\\\\n'
        '- An lấy được $%d$ bi $\\text{Đ}$, $%d$ bi $X$, $%d$ bi $V$, đạt $%d \\cdot %d + %d \\cdot %d + %d \\cdot (%d) = %d$ (điểm).\\\\\n'
        '- Bình lấy được $%d$ bi $\\text{Đ}$, $%d$ bi $X$, $%d$ bi $V$, đạt $%d \\cdot %d + %d \\cdot %d + %d \\cdot (%d) = %d$ (điểm).\\\\\n'
        'So sánh thấy %s.\n'
        '\\item Nếu bỏ hết bi vàng ra khỏi hộp thì tập kết quả có thể về màu sắc chỉ còn $2$ kết quả là: màu xanh ($X$) và màu đỏ ($\\text{Đ}$).\n'
        '\\end{enumEX}'
    ) % (
        an.count('Đ'), an.count('X'), an.count('V'),
        an.count('Đ'), p1, an.count('X'), p2, an.count('V'), p3, sa,
        bi.count('Đ'), bi.count('X'), bi.count('V'),
        bi.count('Đ'), p1, bi.count('X'), p2, bi.count('V'), p3, sb,
        win_str
    )
    return _p4_wrap(noidungcauhoi, loigiai)
