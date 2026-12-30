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

def bt_dang12_p2_b5_c9_ds6(self):
    while True:
        k_blk = random.choice([2, 3])
        chunks = ['NNN'] * k_blk + [random.choice(['N', 'NN', 'S', 'NS']) for _ in range(4)]
        random.shuffle(chunks)
        s = 'S'.join(chunks)
        if 16 <= len(s) <= 22:
            break
    tot = len(s)
    n_N = s.count('N')
    n_S = s.count('S')
    spaced = ' '.join(list(s))
    noidungcauhoi = 'Tung một đồng xu liên tiếp $%d$ lần ($S$: sấp, $N$: ngửa) thu được dãy kết quả:\\\\\n%s.\\\\\nQuy ước mỗi cụm gồm $3$ lần liên tiếp ra mặt $N$ (độc lập, tách biệt nhau) được $1$ điểm. Xét tính đúng sai của các khẳng định sau:' % (tot, spaced)
    p1 = (
        ('\\True Trong $%d$ lần tung trên, mặt Ngửa ($N$) xuất hiện đúng $%d$ lần' % (tot, n_N),
         'Đúng. Đếm trong dãy thấy có $%d$ chữ $N$.' % n_N),
        ('Trong $%d$ lần tung trên, mặt Ngửa ($N$) xuất hiện đúng $%d$ lần' % (tot, n_N + 2),
         'Sai. Mặt Ngửa xuất hiện đúng $%d$ lần.' % n_N),
    )
    p2 = (
        ('\\True Sự kiện ``Ra mặt Sấp ($S$)\'\' xảy ra $%d$ lần' % n_S,
         'Đúng. Số chữ $S$ trong dãy là $%d - %d = %d$.' % (tot, n_N, n_S)),
        ('Số lần ra mặt Sấp ($S$) luôn bằng số lần ra mặt Ngửa ($N$)',
         'Sai. Có $%d$ lần ra $S$ và $%d$ lần ra $N$.' % (n_S, n_N)),
    )
    p3 = (
        ('\\True Tổng số điểm thu được từ các cụm $3$ chữ $N$ liên tiếp là $%d$ điểm' % k_blk,
         'Đúng. Có đúng $%d$ cụm $NNN$ trong dãy kết quả.' % k_blk),
        ('Tổng số điểm thu được từ các cụm $3$ chữ $N$ liên tiếp là $%d$ điểm' % (k_blk + 1),
         'Sai. Đếm được đúng $%d$ cụm $NNN$.' % k_blk),
    )
    p4 = (
        ('\\True Nếu tiếp tục tung thêm $1$ lần nữa, mặt xuất hiện ở lần đó vẫn có thể là $S$ hoặc $N$',
         'Đúng. Mỗi lần tung đồng xu đều có $2$ kết quả có thể là $S$ và $N$.'),
        ('Sự kiện ``Tất cả các lần tung đều ra mặt $N$\'\' đã xảy ra trong dãy trên',
         'Sai. Trong dãy vẫn có $%d$ lần xuất hiện mặt $S$.' % n_S),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
