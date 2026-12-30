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


def bt_dang11_p4_b1_c9_ds6(self):
    a = random.randint(14, 22)
    b = random.randint(10, 16)
    c = random.randint(18, 26)
    mx_abc = max(a, b, c)
    n_max = a + b + c + mx_abc + random.choice([4, 6])
    # Can 2*x + 2 > mx_abc (de D nhieu nhat) va a + b + c + (2*x + 2) <= n_max
    low_x = (mx_abc - 2) // 2 + 1
    high_x = (n_max - (a + b + c) - 2) // 2
    while high_x < low_x + 1:
        n_max += 4
        high_x = (n_max - (a + b + c) - 2) // 2
    sols = list(range(low_x, high_x + 1))
    noidungcauhoi = (
        'Bảng thống kê số phần tử của bốn nhóm $A, B, C, D$ được cho dưới đây (với $x \\in \\mathbb{N}$):\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Số phần tử & $%d$ & $%d$ & $%d$ & $2x + 2$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm tất cả các số tự nhiên $x$ sao cho nhóm $D$ có số phần tử lớn nhất (lớn hơn hẳn cả $A, B, C$) và tổng số phần tử của cả bốn nhóm không vượt quá $%d$.\n'
        '\\item Với giá trị $x$ lớn nhất tìm được ở câu a), hãy tính tổng số phần tử của cả bảng.\n'
        '\\end{enumEX}'
    ) % (a, b, c, n_max)
    s_abc = a + b + c
    x_mx = sols[-1]
    d_mx = 2 * x_mx + 2
    tot_mx = s_abc + d_mx
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Để nhóm $D$ lớn hơn cả $A, B, C$ thì $2x + 2 > %d \\Rightarrow 2x > %d$.\\\\\n'
        'Để tổng số phần tử không vượt quá $%d$ thì $%d + %d + %d + (2x + 2) \\le %d \\Rightarrow 2x + %d \\le %d \\Rightarrow 2x \\le %d$.\\\\\n'
        'Vì $x$ là số tự nhiên nên $%d < 2x \\le %d \\Rightarrow x \\in \\{%s\\}$.\n'
        '\\item Giá trị lớn nhất là $x = %d$, khi đó số phần tử của nhóm $D$ là $2 \\cdot %d + 2 = %d$.\\\\\n'
        'Tổng số phần tử của cả bảng khi đó là: $%d + %d = %d$.\n'
        '\\end{enumEX}'
    ) % (mx_abc, mx_abc - 2, n_max, a, b, c, n_max, s_abc + 2, n_max, n_max - s_abc - 2, mx_abc - 2, n_max - s_abc - 2, ', '.join(str(v) for v in sols), x_mx, x_mx, d_mx, s_abc, d_mx, tot_mx)
    return _p4_wrap(noidungcauhoi, loigiai)
