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


def bt_dang15_p2_b5_c8_hh6(self):
    v = random.choice(['O', 'M', 'A'])
    n0 = random.choice([4, 5, 6])
    k = random.choice([2, 3])
    n1 = n0 + k
    c0 = n0 * (n0 - 1) // 2
    c1 = n1 * (n1 - 1) // 2
    diff = c1 - c0
    noidungcauhoi = ('Ban đầu có $n$ tia phân biệt chung gốc $%s$ ($n \\ge 2$), không có hai tia nào đối nhau, tạo thành tất cả $%d$ góc. Sau đó người ta vẽ thêm $%d$ tia phân biệt chung gốc $%s$ nữa (vẫn bảo đảm không có hai tia nào đối nhau).' % (v, c0, k, v))
    pair1 = (
        ('\\True Số tia ban đầu là $n = %d$ tia' % n0,
         'Đúng. Ta có $\\dfrac{n(n - 1)}{2} = %d \\Rightarrow n(n - 1) = %d = %d \\cdot %d$, suy ra $n = %d$.' % (c0, 2 * c0, n0, n0 - 1, n0)),
        ('Số tia ban đầu là $n = %d$ tia' % (n0 + 1),
         'Sai. Vì $\\dfrac{%d \\cdot %d}{2} = %d \\neq %d$; giải phương trình $\\dfrac{n(n - 1)}{2} = %d$ được $n = %d$.' % (n0 + 1, n0, (n0 + 1) * n0 // 2, c0, c0, n0)),
    )
    pair2 = (
        ('\\True Sau khi vẽ thêm, tổng số tia chung gốc $%s$ là $%d$ tia và tổng số góc tạo thành bằng $%d$ góc' % (v, n1, c1),
         'Đúng. Tổng số tia là $%d + %d = %d$ (tia), tạo thành $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).' % (n0, k, n1, n1, n1 - 1, c1)),
        ('Sau khi vẽ thêm, tổng số góc tạo thành bằng $%d$ góc' % (c0 + k),
         'Sai. Khi có $%d$ tia chung gốc, số góc tạo thành là $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).' % (n1, n1, n1 - 1, c1)),
    )
    pair3 = (
        ('\\True Số góc tăng thêm sau khi vẽ thêm $%d$ tia đúng bằng $%d$ góc' % (k, diff),
         'Đúng. Số góc tăng thêm là: $%d - %d = %d$ (góc).' % (c1, c0, diff)),
        ('Số góc tăng thêm đúng bằng $\\dfrac{%d \\cdot %d}{2} = %d$ góc' % (k, k - 1, k * (k - 1) // 2),
         'Sai. Ngoài các góc tạo bởi $%d$ tia mới với nhau, mỗi tia mới còn ghép với $%d$ tia ban đầu nên tổng cộng tăng thêm $%d$ góc.' % (k, n0, diff)),
    )
    pair4 = (
        ('\\True Với mọi số nguyên $n \\ge 2$, số góc tạo bởi $n$ tia chung gốc là $\\dfrac{n(n - 1)}{2}$ luôn là một số nguyên' % (),
         'Đúng. Vì trong hai số tự nhiên liên tiếp $n$ và $n - 1$ luôn có một số chẵn nên tích $n(n - 1)$ luôn chia hết cho $2$.' % ()),
        ('Tổng số góc tạo bởi $n$ tia chung gốc luôn là một số chẵn' % (),
         'Sai. Chẳng hạn với $n = 3$ tia hoặc $n = 6$ tia, số góc lần lượt là $3$ và $15$ (đều là số lẻ).' % ()),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
