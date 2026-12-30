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


def bt_dang10_p2_b5_c8_hh6(self):
    v = random.choice(['O', 'M', 'A'])
    n = random.choice([4, 5, 6])
    cnt = n * (n - 1) // 2
    cnt_plus = (n + 1) * n // 2
    diff_1 = cnt_plus - cnt
    noidungcauhoi = ('Cho $%d$ tia phân biệt chung gốc $%s$, trong đó không có hai tia nào đối nhau.' % (n, v))
    pair1 = (
        ('\\True Tổng số góc có hai cạnh là hai trong $%d$ tia đã cho là $%d$ góc' % (n, cnt),
         'Đúng. Mỗi cặp $2$ tia trong $%d$ tia chung gốc tạo một góc nên số góc là $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).' % (n, n, n - 1, cnt)),
        ('Tổng số góc có hai cạnh là hai trong $%d$ tia đã cho là $%d$ góc' % (n, n * (n - 1)),
         'Sai. Vì mỗi góc $\\widehat{x%sy}$ và $\\widehat{y%sx}$ là cùng một góc nên số góc là $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).' % (v, v, n, n - 1, cnt)),
    )
    pair2 = (
        ('\\True Nếu vẽ thêm $1$ tia phân biệt chung gốc $%s$ (không trùng và không đối tia nào) thì số góc tăng thêm đúng $%d$ góc' % (v, diff_1),
         'Đúng. Tia mới ghép với $%d$ tia cũ tạo thêm $%d$ góc mới (tổng cộng có $\\dfrac{%d \\cdot %d}{2} = %d$ góc).' % (n, diff_1, n + 1, n, cnt_plus)),
        ('Nếu vẽ thêm $1$ tia phân biệt chung gốc $%s$ thì số góc tăng thêm đúng $1$ góc' % v,
         'Sai. Tia mới ghép lần lượt với từng tia trong $%d$ tia ban đầu nên tăng thêm $%d$ góc.' % (n, n)),
    )
    pair3 = (
        ('\\True Trong $%d$ góc tạo thành không có góc nào là góc bẹt' % cnt,
         'Đúng. Vì trong $%d$ tia đã cho không có hai tia nào đối nhau nên không có góc bẹt nào.' % n),
        ('Nếu có đúng $2$ tia đối nhau trong $%d$ tia chung gốc thì có $2$ góc bẹt tạo thành' % n,
         'Sai. Mỗi cặp $2$ tia đối nhau tạo đúng $1$ góc bẹt.' % ()),
    )
    pair4 = (
        ('\\True Nếu chỉ lấy $3$ tia bất kì trong $%d$ tia đã cho thì số góc tạo bởi $3$ tia đó là $3$ góc' % n,
         'Đúng. Ba tia chung gốc đôi một phân biệt tạo thành $\\dfrac{3 \\cdot 2}{2} = 3$ góc.' % ()),
        ('Tổng số góc tạo bởi $%d$ tia chung gốc luôn nhỏ hơn $%d$' % (n, cnt),
         'Sai. Tổng số góc đúng bằng $%d$ góc.' % cnt),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
