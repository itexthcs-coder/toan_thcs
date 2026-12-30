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

def bt_dang10_p2_b5_c9_ds6(self):
    x_set = sorted(random.sample([1, 2, 3, 4], 3))
    y_set = sorted(random.sample([0, 2, 4, 5, 6], 4))
    nums = [10 * a + b for a in x_set for b in y_set]
    tot = len(nums)
    evens = [z for z in nums if z % 2 == 0]
    div5 = [z for z in nums if z % 5 == 0]
    thresh = 25
    gt_t = [z for z in nums if z > thresh]
    noidungcauhoi = (
        'Chọn ngẫu nhiên một chữ số $a$ từ tập $X = \\{%s\\}$ và một chữ số $b$ từ tập $Y = \\{%s\\}$ để ghép thành số tự nhiên có hai chữ số $\\overline{ab}$. '
        'Xét tính đúng sai của các khẳng định sau:'
    ) % ('; '.join(str(x) for x in x_set), '; '.join(str(y) for y in y_set))
    p1 = (
        ('\\True Có tất cả $%d$ số có hai chữ số $\\overline{ab}$ có thể tạo thành' % tot,
         'Đúng. Có $3$ cách chọn $a$ và $4$ cách chọn $b$, tạo thành $3 \\cdot 4 = %d$ số.' % tot),
        ('Có tất cả $7$ số có hai chữ số $\\overline{ab}$ có thể tạo thành',
         'Sai. Số kết quả là $3 \\cdot 4 = 12$ số, không phải $3 + 4 = 7$.'),
    )
    p2 = (
        ('\\True Có $%d$ kết quả để sự kiện ``Số $\\overline{ab}$ chia hết cho $2$\'\' xảy ra' % len(evens),
         'Đúng. Số chẵn có tận cùng $b \\in \\{%s\\}$, có $3 \\cdot %d = %d$ số.' % ('; '.join(str(y) for y in y_set if y % 2 == 0), sum(1 for y in y_set if y % 2 == 0), len(evens))),
        ('Có $%d$ kết quả để sự kiện ``Số $\\overline{ab}$ chia hết cho $2$\'\' xảy ra' % (len(evens) - 2),
         'Sai. Số kết quả đúng là $%d$.' % len(evens)),
    )
    p3 = (
        ('\\True Có $%d$ kết quả để sự kiện ``Số $\\overline{ab}$ chia hết cho $5$\'\' xảy ra' % len(div5),
         'Đúng. Tận cùng $b \\in \\{%s\\}$ cho $%d$ số chia hết cho $5$.' % ('; '.join(str(y) for y in y_set if y % 5 == 0), len(div5))),
        ('Có $%d$ kết quả để sự kiện ``Số $\\overline{ab}$ chia hết cho $5$\'\' xảy ra' % (len(div5) + 3),
         'Sai. Chỉ có $%d$ số chia hết cho $5$.' % len(div5)),
    )
    p4 = (
        ('\\True Có $%d$ kết quả thuận lợi cho sự kiện ``Số $\\overline{ab}$ lớn hơn $25$\'\'' % len(gt_t),
         'Đúng. Liệt kê các số $> 25$ trong $12$ số tạo được có đúng $%d$ số.' % len(gt_t)),
        ('Không có số $\\overline{ab}$ nào lớn hơn $25$',
         'Sai. Có $%d$ số lớn hơn $25$.' % len(gt_t)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
