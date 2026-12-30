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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')


def bt_dang13_p2_b3_c9_ds6(self):
    x_val = random.randint(8, 15)
    d_v = random.choice([4, 6, 8])
    a = random.randint(10, 18)
    b, c, d = x_val, 2 * x_val, x_val + d_v
    tot = a + b + c + d
    noidungcauhoi = (
        'Một biểu đồ cột biểu diễn bốn số liệu của $A, B, C, D$ biết tổng của cả bốn cột bằng $%d$, với chiều cao các cột tương ứng ghi trong bảng:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|}\n'
        '\\hline\n'
        'Cột & $A$ & $B$ & $C$ & $D$ \\\\\n'
        '\\hline\n'
        'Chiều cao (giá trị) & $%d$ & $x$ & $2x$ & $x + %d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Xét tính đúng sai của các khẳng định sau:'
    ) % (tot, a, d_v)
    p1 = (
        ('\\True Giá trị $x = %d$' % x_val,
         'Đúng. Ta có $%d + x + 2x + (x + %d) = %d \\Rightarrow 4x = %d \\Rightarrow x = %d$.' % (a, d_v, tot, 4 * x_val, x_val)),
        ('Giá trị $x = %d$' % (x_val + 2),
         'Sai. Giải phương trình $4x + %d = %d$ cho $x = %d$.' % (a + d_v, tot, x_val)),
    )
    p2 = (
        ('\\True Cột $C$ cao nhất trên biểu đồ với giá trị $%d$' % c,
         'Đúng. Bốn cột có giá trị $%d, %d, %d, %d$, nên $C$ cao nhất ($%d$).' % (a, b, c, d, c)),
        ('Cột $D$ cao hơn cột $C$',
         'Sai. Cột $C = %d$, còn cột $D = %d < %d$.' % (c, d, c)),
    )
    p3 = (
        ('\\True Nếu trục đứng chia bước $5$ đơn vị thì đỉnh cột $C$ vượt qua vạch chia $%d$' % ((c // 5) * 5 - 1),
         'Đúng. Vì $%d > %d$.' % (c, (c // 5) * 5 - 1)),
        ('Chênh lệch chiều cao giữa cột $D$ và cột $B$ bằng $%d$' % (d_v + 2),
         'Sai. Chênh lệch là $(x + %d) - x = %d$.' % (d_v, d_v)),
    )
    p4 = (
        ('\\True Hiệu giữa cột $C$ và cột $B$ bằng đúng $%d$' % (c - b),
         'Đúng. $C - B = 2x - x = x = %d$.' % x_val),
        ('Tổng chiều cao hai cột $A$ và $B$ bằng $%d$' % (a + b + 4),
         'Sai. Tổng $A + B = %d + %d = %d$.' % (a, b, a + b)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
