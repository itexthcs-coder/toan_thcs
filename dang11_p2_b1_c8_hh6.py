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

def bt_dang11_p2_b1_c8_hh6(self):
    n = random.choice([5, 6, 7, 8, 9])
    c_all = int(sp.binomial(n, 2))
    ans = int(sp.binomial(n, 2) - sp.binomial(3, 2) + 1)
    cross = 3 * (n - 3)
    noidungcauhoi = ('Cho $%d$ điểm phân biệt, trong đó có đúng $3$ điểm thẳng hàng, ngoài ra không có ba điểm nào khác thẳng hàng. Vẽ các đường thẳng đi qua các cặp điểm trong $%d$ điểm đó.' % (n, n))
    pair1 = (
        ('\\True Nếu không có ba điểm nào thẳng hàng thì số đường thẳng vẽ được qua $%d$ điểm là $%d$' % (n, c_all),
         'Đúng. Với $%d$ điểm không có ba điểm nào thẳng hàng thì vẽ được $\\dfrac{%d \\cdot %d}{2} = %d$ đường thẳng.' % (n, n, n - 1, c_all)),
        ('Nếu không có ba điểm nào thẳng hàng thì số đường thẳng vẽ được qua $%d$ điểm là $%d$' % (n, n * (n - 1)),
         'Sai. Số đường thẳng vẽ được là $\\dfrac{%d \\cdot %d}{2} = %d$.' % (n, n - 1, c_all)),
    )
    pair2 = (
        ('\\True Ba điểm thẳng hàng tạo thành đúng $1$ đường thẳng thay vì $3$ đường thẳng nên số đường thẳng bị giảm đi $2$' % (),
         'Đúng. Nếu không thẳng hàng, $3$ điểm tạo ra $3$ đường thẳng, nhưng vì chúng thẳng hàng nên chỉ tạo $1$ đường thẳng chung, do đó giảm đi $3 - 1 = 2$ đường thẳng.'),
        ('Vì có $3$ điểm thẳng hàng nên số đường thẳng giảm đi $3$ so với trường hợp không có ba điểm nào thẳng hàng' % (),
         'Sai. Ba điểm thẳng hàng vẫn tạo được $1$ đường thẳng chung, nên số đường thẳng chỉ giảm đi $3 - 1 = 2$ đường thẳng.'),
    )
    pair3 = (
        ('\\True Tổng số đường thẳng phân biệt vẽ được từ $%d$ điểm đã cho là $%d$ đường thẳng' % (n, ans),
         'Đúng. Số đường thẳng phân biệt vẽ được là $%d - 2 = %d$ (đường thẳng).' % (c_all, ans)),
        ('Tổng số đường thẳng phân biệt vẽ được từ $%d$ điểm đã cho là $%d$ đường thẳng' % (n, c_all - 3),
         'Sai. Số đường thẳng vẽ được phải là $%d - (3 - 1) = %d$ (đường thẳng).' % (c_all, ans)),
    )
    pair4 = (
        ('\\True Số đường thẳng nối từ $3$ điểm thẳng hàng đến $%d$ điểm còn lại là $%d$ đường thẳng' % (n - 3, cross),
         'Đúng. Mỗi điểm trong $3$ điểm thẳng hàng nối với $%d$ điểm còn lại cho $%d$ đường thẳng phân biệt, tổng cộng có $3 \\cdot %d = %d$ đường thẳng.' % (n - 3, n - 3, n - 3, cross)),
        ('Số đường thẳng nối từ $3$ điểm thẳng hàng đến $%d$ điểm còn lại là $%d$ đường thẳng' % (n - 3, n - 3),
         'Sai. Vì $3$ điểm đó phân biệt nên khi nối với $%d$ điểm còn lại ta được $3 \\cdot %d = %d$ đường thẳng phân biệt.' % (n - 3, n - 3, cross)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
