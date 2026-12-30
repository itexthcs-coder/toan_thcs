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

def bt_dang12_p2_b4_c9_ds6(self):
    x_val = random.randint(4, 9)
    a1, a2 = random.sample([2, 3, 4], 2)
    b1 = random.randint(1, 5)
    b2 = random.randint(1, 5)
    # 3 groups A, B, C: I = [2x+b1, x+3, 3x-1], II = [x+b2, 2x+1, 2x+4]
    v1 = [2 * x_val + b1, x_val + 3, 3 * x_val - 1]
    v2 = [x_val + b2, 2 * x_val + 1, 2 * x_val + 4]
    s1 = sum(v1)
    s2 = sum(v2)
    const1 = b1 + 2
    const2 = b2 + 5
    noidungcauhoi = (
        'Bảng thống kê sau cho biết chiều cao (tính theo đơn vị quy ước) các cột của một biểu đồ cột kép (với $x$ là số tự nhiên):\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|}\n'
        '\\hline\n'
        'Nhóm & $A$ & $B$ & $C$ \\\\\n'
        '\\hline\n'
        'Dãy $I$ & $2x + %d$ & $x + 3$ & $3x - 1$ \\\\\n'
        '\\hline\n'
        'Dãy $II$ & $x + %d$ & $2x + 1$ & $2x + 4$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Biết tổng ba cột của dãy $I$ bằng $%d$. Xét tính đúng sai của các khẳng định sau:'
    ) % (b1, b2, s1)
    p1 = (
        ('\\True Giá trị của số tự nhiên $x$ bằng $%d$' % x_val,
         'Đúng. Ta có $(2x + %d) + (x + 3) + (3x - 1) = %d \\Rightarrow 6x + %d = %d \\Rightarrow x = %d$.' % (b1, s1, const1, s1, x_val)),
        ('Giá trị của số tự nhiên $x$ bằng $%d$' % (x_val + 2),
         'Sai. Giải phương trình $6x + %d = %d$ thu được $x = %d$.' % (const1, s1, x_val)),
    )
    p2 = (
        ('\\True Tổng ba cột của dãy $II$ bằng $%d$' % s2,
         'Đúng. Tổng dãy $II$ là $5x + %d = 5 \\cdot %d + %d = %d$.' % (const2, x_val, const2, s2)),
        ('Tổng ba cột của dãy $II$ bằng $%d$' % (s2 + 5),
         'Sai. Thay $x = %d$ vào $5x + %d$ được tổng dãy $II$ bằng $%d$.' % (x_val, const2, s2)),
    )
    mx1 = max(v1)
    idx_mx1 = v1.index(mx1)
    lbls_s = ['$A$', '$B$', '$C$']
    p3 = (
        ('\\True Trong dãy $I$, nhóm %s có cột cao nhất ($%d$)' % (lbls_s[idx_mx1], mx1),
         'Đúng. Ba cột dãy $I$ là $%d, %d, %d$; cao nhất tại %s bằng $%d$.' % (v1[0], v1[1], v1[2], lbls_s[idx_mx1], mx1)),
        ('Trong dãy $I$, nhóm $B$ luôn có cột cao nhất',
         'Sai. Tại $B$ giá trị bằng $%d$, nhỏ hơn tại %s ($%d$).' % (v1[1], lbls_s[idx_mx1], mx1)),
    )
    diff_b = abs(v1[1] - v2[1])
    p4 = (
        ('\\True Tại nhóm $B$, hai cột chênh lệch nhau $%d$ đơn vị' % diff_b,
         'Đúng. Tại $B$, dãy $I$ là $%d$, dãy $II$ là $%d$, chênh lệch là $|%d - %d| = %d$.' % (v1[1], v2[1], v1[1], v2[1], diff_b)),
        ('Tại nhóm $B$, hai cột có chiều cao bằng nhau',
         'Sai. Tại $B$ hai giá trị là $%d$ và $%d$, khác nhau $%d$ đơn vị.' % (v1[1], v2[1], diff_b)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
