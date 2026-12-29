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

def bt_dang13_p2_b1_c8_hh6(self):
    n = random.choice([6, 7, 8, 9, 10, 11, 12])
    S = int(sp.binomial(n, 2))
    S_next = int(sp.binomial(n + 1, 2))
    noidungcauhoi = ('Cho $n$ điểm phân biệt ($n \\ge 2$), trong đó không có ba điểm nào thẳng hàng. Biết rằng qua từng cặp hai điểm trong $n$ điểm đó ta vẽ được tất cả $%d$ đường thẳng.' % S)
    pair1 = (
        ('\\True Giá trị của $n$ thỏa mãn đẳng thức $n(n - 1) = %d$' % (2 * S),
         'Đúng. Số đường thẳng vẽ được qua $n$ điểm (không có ba điểm nào thẳng hàng) là $\\dfrac{n(n - 1)}{2} = %d$, suy ra $n(n - 1) = %d$.' % (S, 2 * S)),
        ('Giá trị của $n$ thỏa mãn đẳng thức $n(n - 1) = %d$' % S,
         'Sai. Vì mỗi đường thẳng bị tính $2$ lần nên $\\dfrac{n(n - 1)}{2} = %d$, tức là $n(n - 1) = %d$.' % (S, 2 * S)),
    )
    pair2 = (
        ('\\True Số điểm ban đầu là $n = %d$' % n,
         'Đúng. Vì $%d \\cdot %d = %d$ nên $n = %d$.' % (n, n - 1, 2 * S, n)),
        ('Số điểm ban đầu là $n = %d$' % (n + 1),
         'Sai. Thử lại với $n = %d$ ta có $\\dfrac{%d \\cdot %d}{2} = %d \\ne %d$; giá trị đúng là $n = %d$.' % (n + 1, n + 1, n, S_next, S, n)),
    )
    pair3 = (
        ('\\True Nếu lấy thêm $1$ điểm mới sao cho trong $n + 1$ điểm vẫn không có ba điểm nào thẳng hàng thì số đường thẳng tăng thêm đúng $%d$ đường thẳng' % n,
         'Đúng. Điểm mới nối với $%d$ điểm ban đầu tạo thêm đúng $%d$ đường thẳng mới.' % (n, n)),
        ('Nếu lấy thêm $1$ điểm mới sao cho trong $n + 1$ điểm vẫn không có ba điểm nào thẳng hàng thì số đường thẳng tăng thêm là $%d$ đường thẳng' % (n + 1),
         'Sai. Điểm mới nối với $%d$ điểm đã có chỉ tạo thêm $%d$ đường thẳng mới.' % (n, n)),
    )
    pair4 = (
        ('\\True Khi có $%d$ điểm không có ba điểm nào thẳng hàng thì tổng số đường thẳng vẽ được là $%d$' % (n + 1, S_next),
         'Đúng. Tổng số đường thẳng là $%d + %d = %d$ (hay $\\dfrac{%d \\cdot %d}{2} = %d$).' % (S, n, S_next, n + 1, n, S_next)),
        ('Khi có $%d$ điểm không có ba điểm nào thẳng hàng thì tổng số đường thẳng vẽ được là $%d$' % (n + 1, S + n - 1),
         'Sai. Số đường thẳng tăng thêm là $%d$ nên tổng số đường thẳng phải là $%d + %d = %d$.' % (n, S, n, S_next)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
