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

def bt_dang9_p2_b5_c9_ds6(self):
    a = random.randint(10, 15)
    b = a + random.randint(13, 19)
    pool = list(range(a, b + 1))
    n_tot = len(pool)
    div3 = [z for z in pool if z % 3 == 0]
    primes = [z for z in pool if sp.isprime(z)]
    squares = [z for z in pool if int(math.isqrt(z))**2 == z]
    rem1_4 = [z for z in pool if z % 4 == 1]
    noidungcauhoi = 'Chọn ngẫu nhiên một số tự nhiên thuộc tập hợp $A = \\{x \\in \\mathbb{N} \\mid %d \\le x \\le %d\\}$. Xét tính đúng sai của các khẳng định sau:' % (a, b)
    p1 = (
        ('\\True Phép thử có tất cả $%d$ kết quả có thể xảy ra' % n_tot,
         'Đúng. Số phần tử của $A$ là $%d - %d + 1 = %d$.' % (b, a, n_tot)),
        ('Phép thử có tất cả $%d$ kết quả có thể xảy ra' % (b - a),
         'Sai. Số phần tử của $A$ là $%d - %d + 1 = %d$.' % (b, a, n_tot)),
    )
    p2 = (
        ('\\True Có đúng $%d$ kết quả để sự kiện ``Số được chọn chia hết cho $3$\'\' xảy ra' % len(div3),
         'Đúng. Các số chia hết cho $3$ trong $A$ là: $%s$ ($%d$ số).' % ('; '.join(str(x) for x in div3), len(div3))),
        ('Có đúng $%d$ kết quả để sự kiện ``Số được chọn chia hết cho $3$\'\' xảy ra' % (len(div3) + 2),
         'Sai. Chỉ có $%d$ số chia hết cho $3$ trong $A$.' % len(div3)),
    )
    p3 = (
        ('\\True Tập hợp các kết quả để sự kiện ``Số được chọn là số nguyên tố\'\' xảy ra gồm $%d$ phần tử' % len(primes),
         'Đúng. Các số nguyên tố trong $A$ là: $%s$ ($%d$ số).' % ('; '.join(str(x) for x in primes), len(primes))),
        ('Sự kiện ``Số được chọn là số nguyên tố\'\' gồm đúng $%d$ kết quả' % (len(primes) + 3),
         'Sai. Trong $A$ chỉ có $%d$ số nguyên tố.' % len(primes)),
    )
    if squares:
        p4 = (
            ('\\True Có $%d$ kết quả thuận lợi để sự kiện ``Số được chọn là số chính phương\'\' xảy ra' % len(squares),
             'Đúng. Các số chính phương trong $A$ là: $%s$.' % ('; '.join(str(x) for x in squares))),
            ('Trong tập hợp $A$ không có bất kì số chính phương nào',
             'Sai. Trong $A$ có số chính phương là $%s$.' % ('; '.join(str(x) for x in squares))),
        )
    else:
        p4 = (
            ('\\True Có $%d$ kết quả để sự kiện ``Số được chọn chia cho $4$ dư $1$\'\' xảy ra' % len(rem1_4),
             'Đúng. Các số chia cho $4$ dư $1$ trong $A$ là: $%s$.' % ('; '.join(str(x) for x in rem1_4))),
            ('Có $%d$ kết quả để sự kiện ``Số được chọn chia cho $4$ dư $1$\'\' xảy ra' % (len(rem1_4) + 2),
             'Sai. Có đúng $%d$ số thỏa mãn điều kiện.' % len(rem1_4)),
        )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
