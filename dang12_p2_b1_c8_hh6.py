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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang12_p2_b1_c8_hh6(self):
    n = random.choice([6, 7, 8, 9, 10])
    c_all = int(sp.binomial(n, 2))
    c_4 = int(sp.binomial(4, 2))
    ans = int(sp.binomial(n, 2) - sp.binomial(4, 2) + 1)
    c_rem = int(sp.binomial(n - 4, 2))
    cross = 4 * (n - 4)
    noidungcauhoi = ('Cho $%d$ điểm phân biệt, trong đó có đúng $4$ điểm thẳng hàng, ngoài ra không có ba điểm nào khác thẳng hàng. Cứ qua hai điểm ta vẽ một đường thẳng.' % n)
    pair1 = (
        ('\\True Bốn điểm thẳng hàng làm số đường thẳng giảm đi $%d$ đường thẳng so với trường hợp không có ba điểm nào thẳng hàng' % (c_4 - 1),
         'Đúng. Với $4$ điểm không thẳng hàng vẽ được $\\dfrac{4 \\cdot 3}{2} = 6$ đường thẳng; khi $4$ điểm thẳng hàng chỉ có $1$ đường thẳng, nên giảm $6 - 1 = 5$ đường thẳng.'),
        ('Bốn điểm thẳng hàng làm số đường thẳng giảm đi $6$ đường thẳng so với trường hợp không có ba điểm nào thẳng hàng' % (),
         'Sai. Qua $4$ điểm thẳng hàng vẫn có $1$ đường thẳng đi qua cả $4$ điểm, nên số đường thẳng giảm đi $6 - 1 = 5$.'),
    )
    pair2 = (
        ('\\True Tổng số đường thẳng phân biệt vẽ được từ $%d$ điểm đã cho là $%d$ đường thẳng' % (n, ans),
         'Đúng. Tổng số đường thẳng vẽ được là $\\dfrac{%d \\cdot %d}{2} - 5 = %d - 5 = %d$ (đường thẳng).' % (n, n - 1, c_all, ans)),
        ('Tổng số đường thẳng phân biệt vẽ được từ $%d$ điểm đã cho là $%d$ đường thẳng' % (n, c_all - 4),
         'Sai. Phải lấy $%d - (6 - 1) = %d$ (đường thẳng).' % (c_all, ans)),
    )
    pair3 = (
        ('\\True Số đường thẳng nối các cặp điểm trong $%d$ điểm còn lại (không thuộc đường thẳng chứa $4$ điểm) là $%d$' % (n - 4, c_rem),
         'Đúng. Trong $%d$ điểm còn lại không có ba điểm nào thẳng hàng nên vẽ được $\\dfrac{%d \\cdot %d}{2} = %d$ đường thẳng.' % (n - 4, n - 4, n - 5, c_rem)),
        ('Số đường thẳng nối các cặp điểm trong $%d$ điểm còn lại (không thuộc đường thẳng chứa $4$ điểm) là $%d$' % (n - 4, c_rem + 2),
         'Sai. Số đường thẳng nối từng cặp trong $%d$ điểm này là $\\dfrac{%d \\cdot %d}{2} = %d$.' % (n - 4, n - 4, n - 5, c_rem)),
    )
    pair4 = (
        ('\\True Kiểm tra lại bằng cách chia nhóm: $1 + %d + %d = %d$ (đường thẳng)' % (cross, c_rem, ans),
         'Đúng. Ta có $1$ đường thẳng qua $4$ điểm thẳng hàng, $4 \\cdot %d = %d$ đường thẳng nối hai nhóm và $%d$ đường thẳng trong nhóm còn lại; tổng cộng $1 + %d + %d = %d$.' % (n - 4, cross, c_rem, cross, c_rem, ans)),
        ('Số đường thẳng nối từ $4$ điểm thẳng hàng tới $%d$ điểm còn lại là $%d$ đường thẳng' % (n - 4, n - 4),
         'Sai. Mỗi điểm trong $4$ điểm thẳng hàng nối với $%d$ điểm còn lại tạo thành $4 \\cdot %d = %d$ đường thẳng phân biệt.' % (n - 4, n - 4, cross)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
