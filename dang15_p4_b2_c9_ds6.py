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


def bt_dang15_p4_b2_c9_ds6(self):
    a = random.randint(10, 14)
    b = random.randint(12, 16)
    c = max(a, b) + random.randint(2, 4)
    # D = 2x + 1 > c  va  2x + 1 <= a + b + c (de D khong qua 50% tong: D <= S_abc)
    s_abc = a + b + c
    # 2x + 1 > c => 2x >= c => x >= ceil(c/2)
    # 2x + 1 <= s_abc => 2x <= s_abc - 1 => x <= (s_abc - 1)//2
    sols = [v for v in range(1, s_abc) if 2 * v + 1 > c and 2 * v + 1 <= s_abc]
    # Chon 3 gia tri cuoi neu qua nhieu, hoac thu hep: them dieu kien x <= upper de ra 2-3 gia tri
    x_max = max(sols)
    # Dat dieu kien tong <= a + b + c + (2*x_max + 1) -> tuong duong khong qua 50% tong la s_abc + (2*x_max+1)
    # Hoac don gian: D <= s_abc luon, thuong cho khoang (s_abc - c)//2 ~ 10 gia tri -> lay upper = a + b + c - 10 hoac chi lay D lon hon c va tong khong vuot qua N_limit!
    x_low = min(sols)
    # Giu khoang 3 nghiem: tu x_low den min(x_low + 2, x_max)
    x_up = min(x_low + 2, x_max)
    sols3 = [v for v in sols if v <= x_up]
    lim_tot = s_abc + (2 * x_up + 1)
    d_best = 2 * x_up + 1
    noidungcauhoi = (
        'Bảng thống kê số phần tử của bốn nhóm $A, B, C, D$ được cho dưới đây (với $x \\in \\mathbb{N}$):\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số phần tử & $%d$ & $%d$ & $%d$ & $2x + 1$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm tất cả các giá trị tự nhiên $x$ sao cho nhóm $D$ có nhiều phần tử nhất (nhiều hơn hẳn cả $A, B, C$) và tổng số phần tử của cả bảng không vượt quá $%d$.\n'
        '\\item Với giá trị $x$ lớn nhất vừa tìm được, nếu vẽ biểu đồ tranh mỗi biểu tượng nguyên ứng với $3$ phần tử thì riêng nhóm $D$ vẽ được nhiều nhất bao nhiêu biểu tượng nguyên (phần còn dư có nhỏ hơn $3$ không)?\n'
        '\\end{enumEX}'
    ) % (a, b, c, lim_tot)
    q_d, r_d = d_best // 3, d_best % 3
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Để nhóm $D$ nhiều hơn hẳn cả $A, B, C$ thì $2x + 1 > %d \\Rightarrow 2x > %d$.\\\\\n'
        'Để tổng số phần tử không vượt quá $%d$ thì $%d + %d + %d + (2x + 1) \\le %d \\Rightarrow 2x \\le %d$.\\\\\n'
        'Vì $x \\in \\mathbb{N}$ nên $%d < 2x \\le %d$, suy ra $x \\in \\{%s\\}$.\n'
        '\\item Với $x = %d$, nhóm $D$ có $2 \\cdot %d + 1 = %d$ (phần tử).\\\\\n'
        'Ta có $%d = 3 \\cdot %d + %d$, nên vẽ được tối đa $%d$ biểu tượng nguyên (phần còn dư $%d < 3$).\n'
        '\\end{enumEX}'
    ) % (c, c - 1, lim_tot, a, b, c, lim_tot, lim_tot - s_abc - 1, c - 1, lim_tot - s_abc - 1, ', '.join(str(v) for v in sols3), x_up, x_up, d_best, d_best, q_d, r_d, q_d, r_d)
    return _p4_wrap(noidungcauhoi, loigiai)
